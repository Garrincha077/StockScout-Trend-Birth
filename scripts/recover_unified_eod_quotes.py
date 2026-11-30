#!/usr/bin/env python3
"""Recover raw Unified quotes from four exact original November Pages artifacts.

This offline utility never evaluates Trend Birth phases, adds owner membership,
modifies observed archives, publishes data or sends notifications. Scalar merge
and chart priority match build_review_snapshot. A quote additionally requires a
dated source chart ending exactly at the artifact's session. Pins identify the
complete output bytes as well as the original ZIP and root manifest.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import tempfile
from urllib.parse import urlsplit
from unittest.mock import patch
import zipfile

import build_review_snapshot as builder
from market_sessions import bar_session_date, exchange_sessions
from recover_kell_history_artifact import PagesArtifact, _materialize_tar

BASE = "https://offline.invalid/"
SOURCE_REPOSITORY = "Garrincha077/StockScout-Unified"
SOURCE_HEAD = "79281c5178837075e6938fd83146782de924b48b"
# Original GitHub artifact metadata, independently preserved at ee2159461733.
SOURCE_ROWS = (
    ("2026-11-23", 45361079072, 14908740778, 160438581,
     "dd28f03b52d3657bf0545d3dd71488541f829639b033ddd276ed14ce870053b9"),
    ("2026-11-24", 45546702411, 14993531122, 161210718,
     "2c7f9201cc3bad967b3c28d81eda2d906b9bf13c9a7a1f67acbcb254d3d1fb80"),
    ("2026-11-25", 45750493320, 15088275288, 162090568,
     "0541de5aa8ca3df44e190310955cdb6fb64385fd72545354689b728ffd29f3ac"),
    ("2026-11-27", 46102672662, 15247577878, 162430824,
     "0f37896b3e1b00f8b857f96190cc5e99908ed787074e46f159dc98450a5a1b61"),
)
TICKER = re.compile(r"[A-Z0-9][A-Z0-9.-]{0,19}\Z")


def canonical(value) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       allow_nan=False) + "\n").encode("utf-8")


def write_exact(path: Path, raw: bytes) -> None:
    """Idempotent regeneration; never silently replace conflicting evidence."""
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError("Refusing to overwrite different evidence: " + str(path))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as target:
        target.write(raw)


def source_pin(row) -> dict:
    day, run, artifact, size, digest = row
    return {"sessionDate": day, "runId": f"{day}-eod-{run}-1",
            "source": {"repository": SOURCE_REPOSITORY, "workflowRunId": run,
                       "headSha": SOURCE_HEAD, "artifactId": artifact,
                       "artifactName": "github-pages", "artifactSize": size,
                       "artifactDigest": "sha256:" + digest}}


def verify_zip(path: Path, pin: dict) -> None:
    source = pin["source"]
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if (path.stat().st_size != source["artifactSize"] or
            "sha256:" + digest != source["artifactDigest"]):
        raise ValueError("Source ZIP differs from exact original artifact")
    with zipfile.ZipFile(path) as packed:
        if packed.namelist().count("artifact.tar") != 1 or packed.testzip():
            raise ValueError("Invalid Pages ZIP")


def check_members(artifact) -> None:
    names = set()
    for member in artifact.tar.getmembers():
        name = member.name.removeprefix("./")
        if not member.isfile():
            continue
        if (name in names or not name or PurePosixPath(name).is_absolute() or
                ".." in PurePosixPath(name).parts):
            raise ValueError("Ambiguous or unsafe archive member: " + name)
        names.add(name)


@contextmanager
def offline_reader(artifact):
    """All loader requests must resolve to this archive, including caught errors."""
    audit = {"reads": set(), "rejected": []}

    def read(url):
        try:
            parts = urlsplit(url)
            if parts.scheme != "https" or parts.query or parts.fragment:
                raise ValueError("Non-archive request refused")
            if parts.netloc == "offline.invalid":
                path = parts.path.lstrip("/")
            elif (parts.netloc == "garrincha077.github.io" and
                  parts.path.startswith("/StockScout-Unified/")):
                path = parts.path.removeprefix("/StockScout-Unified/")
            else:
                raise ValueError("Network fallback refused")
            if ".." in PurePosixPath(path).parts:
                raise ValueError("Archive traversal refused")
            raw = artifact.bytes(path)
            audit["reads"].add(path)
            return raw
        except Exception:
            audit["rejected"].append(url)
            raise

    with patch.object(builder, "_get_bytes", side_effect=read):
        yield audit
    # Chart loading intentionally tolerates read failures in normal builds;
    # recovery must expose those failures instead of hiding a network request.
    if audit["rejected"]:
        raise ValueError("Unresolved archive requests: " + repr(audit["rejected"]))


def price_for(raw: dict, rows: list, day: str):
    previous = None
    for row in rows:
        current = bar_session_date(row)
        if current is None or current > day or (previous is not None and current <= previous):
            raise ValueError("Undated, future, duplicate or unordered chart bar")
        previous = current
    if previous != day:
        return None, "missing_or_stale_archived_chart"
    last = rows[-1]
    close = last[4] if isinstance(last, list) else last["close"]
    # Match the production scalar precedence, but disallow boolean evidence.
    if any(type(raw.get(name)) is bool for name in ("price", "close")) or type(close) is bool:
        raise ValueError("Boolean source price")
    price = builder._number(raw, "price", "close") or float(close)
    if not math.isfinite(price) or price <= 0 or round(price, 6) <= 0:
        raise ValueError("Non-positive/non-finite source quote")
    return round(price, 6), None


def extract(artifact, pin: dict) -> tuple[dict, dict]:
    raw = artifact.bytes("data/manifest.json")
    unified = json.loads(raw)
    day, run = pin["sessionDate"], pin["runId"]
    if ((unified.get("sessionDate"), unified.get("runId"), unified.get("status")) !=
            (day, run, "healthy")):
        raise ValueError("Original root manifest identity/status differs")
    exchange_sessions(day)
    source = dict(pin["source"], unifiedManifestSha256=hashlib.sha256(raw).hexdigest())
    pool, modes = {}, {}
    with offline_reader(artifact) as audit:
        for mode in builder.MODES:
            root = BASE + "data/modes/" + mode + "/"
            manifest = builder.verified_mode_manifest(BASE, unified, mode)
            core = builder._asset_json(root, manifest, "core")
            if not isinstance(core, dict) or not isinstance(core.get("universe"), list):
                raise ValueError("Missing original mode universe: " + mode)
            modes[mode] = root, manifest, core
            for row in builder._rows_for_mode(root, mode, manifest, core):
                ticker = builder._ticker(row)
                if not TICKER.fullmatch(ticker):
                    raise ValueError("Invalid original universe ticker: " + ticker)
                item = pool.setdefault(ticker, {"chartModes": [], "raw": {}})
                if mode not in item["chartModes"]:
                    item["chartModes"].append(mode)
                item["raw"] = ({**item["raw"], **row} if mode == "next"
                               else {**row, **item["raw"]})
        charts = builder._load_preferred_kell_charts(modes, pool)
    prices, excluded = {}, {}
    for ticker in sorted(pool):
        price, reason = price_for(pool[ticker]["raw"], charts.get(ticker, []), day)
        if reason:
            excluded[ticker] = reason
        else:
            prices[ticker] = price
    coverage = len(prices) / len(pool) if pool else 0
    if coverage < 0.99:
        raise ValueError(f"Original raw Unified quote coverage below 99%: {len(prices)}/{len(pool)}")
    record = {"schemaVersion": "trend-birth-recovered-eod-quotes-v1",
              "scope": "unified-as-published", "sessionDate": day, "runId": run,
              "source": source,
              "recovery": {"observedByTrendBirthOnSession": False,
                           "semantics": "raw-prices-captured-in-original-unified-eod-artifact"},
              "priceCount": len(prices), "prices": prices, "excludedTickers": excluded}
    report = {"sessionDate": day, "runId": run, "source": source,
              "unifiedTickerCount": len(pool), "priceCount": len(prices),
              "priceCoveragePct": 100 * coverage, "excludedTickers": excluded,
              "archiveReadCount": len(audit["reads"]), "networkFallbacks": 0}
    return record, report


def recover(zip_path: Path, pin: dict) -> tuple[dict, dict]:
    verify_zip(zip_path, pin)
    with tempfile.TemporaryDirectory() as tmp:
        tar_path = Path(tmp) / "artifact.tar"
        _materialize_tar(zip_path, tar_path)
        artifact = PagesArtifact(tar_path)
        try:
            check_members(artifact)
            return extract(artifact, pin)
        finally:
            artifact.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-zip-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("lab/data/recovered-eod-quotes"))
    parser.add_argument("--pins-output", type=Path,
                        default=Path("scripts/data/recovered-eod-quote-sources.json"))
    args = parser.parse_args()
    pins = []
    for row in SOURCE_ROWS:
        pinned = source_pin(row)
        day = pinned["sessionDate"]
        record, report = recover(args.source_zip_dir / f"unified-eod-{day}.zip", pinned)
        raw = canonical(record)
        digest = hashlib.sha256(raw).hexdigest()
        write_exact(args.output_dir / f"{day}.json", raw)
        pins.append({"sessionDate": day, "runId": record["runId"],
                     "source": record["source"], "quoteFileSha256": digest})
        print(json.dumps(dict(report, quoteFileSha256=digest)), flush=True)
    write_exact(args.pins_output, canonical({
        "schemaVersion": "trend-birth-recovered-eod-quote-sources-v1", "sources": pins}))


if __name__ == "__main__":
    main()
