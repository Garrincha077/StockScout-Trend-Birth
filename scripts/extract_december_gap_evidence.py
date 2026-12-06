#!/usr/bin/env python3
"""Extract earlier chart closes from the exact published December 4 Unified ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile

import recover_unified_eod_quotes as original
from market_sessions import bar_session_date, exchange_sessions
from recover_kell_history_artifact import PagesArtifact, _materialize_tar

from december_gap_evidence import DATES, SOURCE_DAY, RUN, SOURCE


def extract(archive):
    original.verify_zip(archive, {"source": SOURCE})
    with tempfile.TemporaryDirectory() as work:
        tar = Path(work) / "artifact.tar"
        _materialize_tar(archive, tar)
        artifact = PagesArtifact(tar)
        try:
            return extract_verified_tar(artifact)
        finally:
            artifact.close()


def extract_verified_tar(artifact):
    original.check_members(artifact)
    raw = artifact.bytes("data/manifest.json")
    unified = json.loads(raw)
    if (hashlib.sha256(raw).hexdigest() != SOURCE["unifiedManifestSha256"] or
            (unified["sessionDate"], unified["runId"], unified["status"]) != (SOURCE_DAY, RUN, "healthy")):
        raise ValueError("Wrong December 4 source manifest")
    sessions = set(exchange_sessions(SOURCE_DAY))
    if not set(DATES).issubset(sessions):
        raise ValueError("Recovery date is not a verified exchange session")
    builder = original.builder
    modes, pool = {}, {}
    with original.offline_reader(artifact) as audit:
        for mode in builder.MODES:
            root = original.BASE + "data/modes/" + mode + "/"
            manifest = builder.verified_mode_manifest(original.BASE, unified, mode)
            core = builder._asset_json(root, manifest, "core")
            if not isinstance(core, dict) or not isinstance(core.get("universe"), list):
                raise ValueError("Missing original mode universe: " + mode)
            modes[mode] = root, manifest, core
            for row in builder._rows_for_mode(root, mode, manifest, core):
                ticker = builder._ticker(row)
                if not original.TICKER.fullmatch(ticker):
                    raise ValueError("Invalid source ticker")
                item = pool.setdefault(ticker, {"chartModes": []})
                if mode not in item["chartModes"]:
                    item["chartModes"].append(mode)
        charts = builder._load_preferred_kell_charts(modes, pool)
    prices = {day: {} for day in DATES}
    for ticker, rows in sorted(charts.items()):
        days = [bar_session_date(row) for row in rows]
        if (not days or any(not date or date > SOURCE_DAY for date in days) or
                days != sorted(set(days))):
            raise ValueError("Bad chart chronology for " + ticker)
        if days[-1] != SOURCE_DAY:
            continue
        for day in DATES:
            if day not in days:
                continue
            row = rows[days.index(day)]
            close = row[4] if isinstance(row, list) else row["close"]
            if type(close) not in (int, float) or not (0 < close < float("inf")):
                raise ValueError("Invalid chart close")
            prices[day][ticker] = close
    records = {day: {"chartCloses": prices[day], "excludedTickers": sorted(pool.keys() - prices[day].keys())}
               for day in DATES}
    for day, record in records.items():
        coverage = len(record["chartCloses"]) / len(pool)
        if coverage < 0.99:
            raise ValueError(f"{day}: historical chart coverage below 99%: {coverage:%}")
    return {"schemaVersion": "trend-birth-later-unified-chart-gap-v1",
            "sourceSessionDate": SOURCE_DAY, "sourceRunId": RUN, "source": SOURCE,
            "scope": "later-unified-chart-closes-not-original-session-output",
            "observedByTrendBirthOnSession": False, "sourceUniverseSize": len(pool),
            "archiveReadCount": len(audit["reads"]), "networkFallbacks": 0, "sessions": records}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    evidence = extract(args.archive)
    original.write_exact(args.output, original.canonical(evidence))
    print({day: (len(data["chartCloses"]), len(data["excludedTickers"]))
           for day, data in evidence["sessions"].items()})
