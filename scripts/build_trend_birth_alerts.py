#!/usr/bin/env python3
"""Build a no-send Telegram-ready Trend Birth alert payload.

Trend Birth stays credential-free.  This script only compares today's compact
dataset with the latest prior archived dataset and writes grouped text that an
external/Unified sender can deliver later.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_DASHBOARD = "https://stockscout-trend-birth-review-lab.vercel.app/"


def _stage(item: dict) -> int:
    try:
        return int((item.get("trendBirth") or {}).get("stage") or 0)
    except (TypeError, ValueError):
        return 0


def _candidate_map(data: dict) -> dict[str, dict]:
    # Keep Telegram sparse: normal names still require the quality-screened
    # Kell set, while persistent tracked names are always eligible for Trend
    # Birth stage-change alerts even if today's Unified screener missed them.
    quality_rows = (
        data.get("kellCandidates") or []
        if "kellCandidates" in data
        else data.get("unifiedCandidateIndex") or []
    )
    selected = {
        str(item.get("ticker") or "").upper(): item
        for item in quality_rows
        if isinstance(item, dict) and item.get("ticker")
    }
    for item in data.get("trendBirthCandidateIndex") or []:
        if not isinstance(item, dict) or not item.get("ticker") or not item.get("trackedWatchlist"):
            continue
        selected[str(item["ticker"]).upper()] = item
    return selected


def _rank(item: dict) -> tuple:
    return (
        _stage(item),
        float(item.get("kell_score") or 0.0),
        float(item.get("kell_readiness_score") or 0.0),
        float(item.get("kell_quality_score") or 0.0),
        str(item.get("ticker") or ""),
    )


def _checks(item: dict) -> list[str]:
    checks = (item.get("trendBirth") or {}).get("checks") or {}
    labels = (
        ("sma50Rising", "SMA50 rising"),
        ("sma30wRising", "SMA30W rising"),
        ("structureValid", "Structure valid"),
        ("notExtended", "Not extended"),
        ("recentPullbackCompression", "Pullback + EMA compression"),
        ("ema10Rising", "EMA10 rising"),
        ("ema20NonFalling", "EMA20 non-falling"),
        ("ema10AboveEma20", "EMA10 > EMA20"),
        ("closeAboveShortEmas", "Close > EMA10 & EMA20"),
        ("bullishReexpansion", "Bullish EMA re-expansion"),
    )
    return [f"{'✅' if checks.get(key) else '❌'} {label}" for key, label in labels]


def _stage_distribution_text(current: dict) -> str:
    """Use the same complete EOD universe as the verified Review dashboard."""
    radar = current.get("trendBirthRadar") or {}
    if radar.get("schemaVersion") != "trend-birth-radar-v1":
        return ""
    counts = radar.get("stageCounts") or {}
    evaluated = radar.get("evaluatedCount")
    unavailable = radar.get("unavailableCount")
    if (not isinstance(counts, dict)
            or any(type(counts.get(str(i))) is not int or counts[str(i)] < 0 for i in range(5))
            or type(evaluated) is not int or evaluated < 0
            or type(unavailable) is not int or unavailable < 0
            or sum(counts[str(i)] for i in range(5)) != evaluated):
        raise ValueError("Invalid EOD stage distribution")
    buckets = " · ".join(f"{i}/4: {counts[str(i)]}" for i in range(5))
    return ("📊 EOD setupi (Unified + watchlist)\n"
            + buckets
            + f"\nAnalizirano {evaluated}/{evaluated + unavailable}; bez podataka {unavailable}")


def _latest_prior(history_dir: Path, session_date: str) -> tuple[Path | None, dict | None]:
    candidates = sorted(
        (path for path in history_dir.glob("*.json") if path.stem < session_date),
        key=lambda path: path.stem,
        reverse=True,
    )
    for path in candidates:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        return path, data
    return None, None


def _dashboard_url(base: str, publication: dict) -> str:
    base = base.rstrip("/") + "/"
    snapshot = str(publication.get("snapshotId") or "").strip()
    return f"{base}?snapshot={snapshot}" if snapshot else base


def _shortlist(data: dict, key: str) -> list[dict]:
    rows = ((data.get("shortlists") or {}).get(key) or [])
    return [item for item in rows if isinstance(item, dict) and item.get("ticker")]


def build_v2_alerts(current: dict, previous: dict | None, dashboard_url: str) -> dict:
    """Prepare two bounded, grouped messages without ever sending from this repo."""
    weekly = _shortlist(current, "weeklyTrendBirth")[:15]
    kell = _shortlist(current, "kellDaily")[:5]
    prior_has_v2 = ((previous or {}).get("shortlists") or {}).get("schemaVersion") == "stockscout-shortlists-v2"
    old_weekly = {item["ticker"]: item for item in _shortlist(previous or {}, "weeklyTrendBirth")}
    old_kell = {item["ticker"]: item for item in _shortlist(previous or {}, "kellDaily")}
    messages: list[dict] = []

    if prior_has_v2:
        weekly_changed = any(
            item["ticker"] not in old_weekly
            or (item.get("weeklyBirth") or {}).get("stage") != (old_weekly[item["ticker"]].get("weeklyBirth") or {}).get("stage")
            for item in weekly
        ) or set(old_weekly) != {item["ticker"] for item in weekly}
        if weekly_changed:
            lines = ["🌱 WEEKLY BIRTH — early trend shortlist", f"{len(weekly)} candidates", ""]
            if not weekly:
                lines.append("No qualified weekly setups in this session.")
            for item in weekly:
                birth = item.get("weeklyBirth") or {}
                metrics = birth.get("metrics") or {}
                runway = metrics.get("runwayPct")
                runway_text = "blue sky" if runway is None else f"{runway:.0f}% runway"
                lines.append(
                    f"{item['ticker']} · {birth.get('stageLabel', 'Review')} · "
                    f"{metrics.get('baseWeeks', '—')}W base · {metrics.get('weeklyMaClusterPct', '—')}% MA · {runway_text}"
                )
            lines.extend(["", f"View dashboard: {dashboard_url}"])
            messages.append({"kind": "weekly", "text": "\n".join(lines)})

        changed_kell = []
        for item in kell:
            before = old_kell.get(item["ticker"])
            if (
                before is None
                or (item.get("kell_stage") or {}).get("primary") != (before.get("kell_stage") or {}).get("primary")
                or float(item.get("kell_readiness_score") or 0) >= float(before.get("kell_readiness_score") or 0) + 10
            ):
                changed_kell.append(item)
        if changed_kell:
            lines = ["⚡ KELL DAILY — new or improved setups", ""]
            for item in changed_kell[:5]:
                stage = (item.get("kell_stage") or {}).get("primary") or "review"
                lines.append(f"{item['ticker']} · {stage.replace('_', ' ')} · readiness {float(item.get('kell_readiness_score') or 0):.0f}")
            lines.extend(["", f"View dashboard: {dashboard_url}"])
            messages.append({"kind": "kell-daily", "text": "\n".join(lines)})

    return {
        "schemaVersion": "stockscout-alerts-v2",
        "baselineOnly": not prior_has_v2,
        "weeklyCount": len(weekly),
        "kellDailyCount": len(kell),
        "messages": messages,
    }


def build_alerts(
    current: dict,
    previous: dict | None,
    dashboard_url: str,
    max_ready: int = 5,
    intelligence: dict | None = None,
) -> dict:
    current_map = _candidate_map(current)
    previous_map = _candidate_map(previous or {})
    prior_has_radar = any("trendBirth" in item for item in previous_map.values())

    ready: list[dict] = []
    triggers: list[dict] = []
    invalidated: list[dict] = []

    if prior_has_radar:
        for ticker, item in current_map.items():
            # A newly added persistent tracked ticker establishes its baseline
            # first; it must not look like a 0 -> READY/TRIGGER transition.
            if item.get("trackedWatchlist") and ticker not in previous_map:
                continue
            now = _stage(item)
            before = _stage(previous_map.get(ticker, {}))
            if now == 4 and before < 4:
                triggers.append(item)
            elif now == 3 and before < 3:
                ready.append(item)
            elif now == 0 and before >= 3:
                invalidated.append({**item, "_previousStage": before})

    ready.sort(key=_rank, reverse=True)
    triggers.sort(key=_rank, reverse=True)
    invalidated.sort(key=lambda item: (int(item.get("_previousStage") or 0), _rank(item)), reverse=True)

    messages: list[dict] = []
    grouped_eod = intelligence is not None and prior_has_radar
    if ready and not grouped_eod:
        shown = ready[:max_ready]
        lines = [
            "🟠 KELL TREND BIRTH — 3/4 READY",
            f"{len(ready)} new candidate{'s' if len(ready) != 1 else ''}",
            "",
        ]
        for item in shown:
            lines.append(f"{item['ticker']} — 3/4")
            missing = (item.get("trendBirth") or {}).get("missingFor4") or []
            if missing:
                lines.append("❌ Still needed: " + "; ".join(missing))
            lines.append("")
        extra = len(ready) - len(shown)
        if extra:
            lines.append(f"+{extra} additional candidates — View dashboard: {dashboard_url}")
        else:
            lines.append(f"View dashboard: {dashboard_url}")
        messages.append({"kind": "ready", "text": "\n".join(lines).strip()})

    for item in ([] if grouped_eod else triggers):
        lines = [
            "🚀 KELL TREND BIRTH — 4/4 TRIGGER",
            f"{item['ticker']} — 4/4",
            *_checks(item),
            "",
            f"View dashboard: {dashboard_url}",
        ]
        messages.append({"kind": "trigger", "ticker": item["ticker"], "text": "\n".join(lines)})

    if invalidated and not grouped_eod:
        shown = invalidated[:max_ready]
        lines = [
            "⚪ KELL TREND BIRTH — INVALIDATED",
            f"{len(invalidated)} former READY/TRIGGER candidate{'s' if len(invalidated) != 1 else ''}",
            "",
        ]
        lines.extend(
            f"{item['ticker']} — {int(item.get('_previousStage') or 0)}/4 → 0/4"
            for item in shown
        )
        extra = len(invalidated) - len(shown)
        lines.append("")
        if extra:
            lines.append(f"+{extra} additional candidates — View dashboard: {dashboard_url}")
        else:
            lines.append(f"View dashboard: {dashboard_url}")
        messages.append({"kind": "invalidated", "text": "\n".join(lines)})

    if intelligence is not None and prior_has_radar:
        source = intelligence.get("source") or {}
        current_source = current.get("source") or {}
        radar_counts = (current.get("trendBirthRadar") or {}).get("stageCounts") or {}
        if (intelligence.get("schemaVersion") != "trend-birth-intelligence-v1"
                or source.get("sessionDate") != current_source.get("sessionDate")
                or source.get("runId") != current_source.get("runId")
                or intelligence.get("counts") != radar_counts):
            raise ValueError("EOD intelligence is not aligned with alert source")
        lines = [
            "📊 TREND BIRTH — JEDAN EOD SAŽETAK",
            f"Datum: {source['sessionDate']}",
            _stage_distribution_text(current),
        ]
        if intelligence.get("baselineOnly"):
            lines.append("Početno očitanje — povijesne promjene još nisu dostupne.")
        else:
            lines.extend([
                f"Usporedba spremljenih EOD očitanja: {source.get('previousSessionDate')} → {source['sessionDate']}",
                f"Zajednički evaluirano: {intelligence['commonEvaluated']}",
                f"Nova 4/4: {intelligence['newFour']} · Prelazak na 3/4: {intelligence['toReady']}",
                f"Napredovalo: {intelligence['upgrades']} · Nazadovalo: {intelligence['downgrades']}",
            ])
            stability = intelligence.get("stability") or {}
            quality = stability.get("quality") or {}
            four = stability.get("four") or {}
            if quality and four:
                lines.extend([
                    f"Stabilni 3+/4 (≥3 spremljena EOD očitanja): {quality.get('atLeast3', '—')} · 4/4 (≥3 spremljena očitanja): {four.get('atLeast3', '—')}",
                    f"Zadnji padovi: iz 3+/4 {quality.get('latestDropouts', '—')} · iz 4/4 {four.get('latestDropouts', '—')}",
                ])
                q_ret = quality.get("retention") or {}
                f_ret = four.get("retention") or {}
                if q_ret.get("percent") is not None and f_ret.get("percent") is not None:
                    lines.append(
                        f"Povijesni ostanak u sljedećem spremljenom EOD očitanju: 3+/4 {q_ret['percent']:.1f}% "
                        f"({q_ret['eligible']} usporedbi) · 4/4 {f_ret['percent']:.1f}% "
                        f"({f_ret['eligible']} usporedbi)"
                    )
                lines.append("Usporedbe ne potvrđuju stanje u neopaženim burzovnim sesijama.")

            def group(label: str, tickers: list[str], max_names: int = 14) -> None:
                unique = list(dict.fromkeys(tickers))
                shown = ", ".join(unique[:max_names]) or "—"
                more = f" (+{len(unique) - max_names} ostalih)" if len(unique) > max_names else ""
                lines.append(f"{label} ({len(unique)}): {shown}{more}")

            group("Nova 4/4 · cijeli univerzum", intelligence.get("newFourTickers") or [])
            group("Novi 3/4 · cijeli univerzum", intelligence.get("readyTickers") or [], 10)
            group("Kell/tracked 4/4", [item["ticker"] for item in triggers])
            group("Kell/tracked 3/4", [item["ticker"] for item in ready], 10)
            group("Kell/tracked invalidirani", [item["ticker"] for item in invalidated], 10)
        lines.append("View dashboard: " + dashboard_url)
        messages.append({"kind": "intelligence-eod", "text": "\n".join(lines)})

    distribution = _stage_distribution_text(current)
    if distribution:
        for message in messages:
            if message["kind"] == "intelligence-eod":
                continue  # Full distribution already present in this one EOD digest.
            lines = message["text"].splitlines()
            link_at = next(i for i, line in enumerate(lines) if "View dashboard:" in line)
            lines[link_at:link_at] = [distribution, ""]
            message["text"] = "\n".join(lines)

    return {
        "schemaVersion": "trend-birth-alerts-v1",
        "sessionDate": (current.get("source") or {}).get("sessionDate"),
        "baselineOnly": not prior_has_radar,
        "readyCount": len(ready),
        "triggerCount": len(triggers),
        "invalidatedCount": len(invalidated),
        "dashboardUrl": dashboard_url,
        "messages": messages,
        "v2": build_v2_alerts(current, previous, dashboard_url),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--current", required=True)
    parser.add_argument("--history-dir", required=True)
    parser.add_argument("--publication", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--dashboard-url", default=DEFAULT_DASHBOARD)
    parser.add_argument("--max-ready", type=int, default=5)
    parser.add_argument("--intelligence", help="Optional verified full-universe EOD transitions")
    args = parser.parse_args()

    current = json.loads(Path(args.current).read_text(encoding="utf-8"))
    publication = json.loads(Path(args.publication).read_text(encoding="utf-8"))
    source = current.get("source") or {}
    keys = ("sessionDate", "runId", "unifiedManifestSha256")
    if any(source.get(key) != publication.get(key) for key in keys):
        raise ValueError("Alert data and Review publication have different sources")
    session_date = str(source.get("sessionDate") or "")
    prior_path, previous = _latest_prior(Path(args.history_dir), session_date)
    intelligence = json.loads(Path(args.intelligence).read_text(encoding="utf-8")) if args.intelligence else None
    payload = build_alerts(
        current,
        previous,
        _dashboard_url(args.dashboard_url, publication),
        max_ready=max(1, args.max_ready),
        intelligence=intelligence,
    )
    payload["previousSessionDate"] = (
        (previous.get("source") or {}).get("sessionDate") if previous else None
    )
    payload["previousPath"] = str(prior_path) if prior_path else None
    payload["source"] = {key: source[key] for key in keys}
    payload["reviewSnapshotId"] = publication["snapshotId"]

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "status": "ok",
        "baselineOnly": payload["baselineOnly"],
        "ready": payload["readyCount"],
        "triggers": payload["triggerCount"],
        "invalidated": payload["invalidatedCount"],
        "messages": len(payload["messages"]),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
