"""Fail before Git publication if an EOD bundle is stale, mixed or incomplete.

Only local, already generated inputs. No provider calls or archive repairs.
"""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path

from archive_trend_birth_closes import extract, load_prices
from december_gap_evidence import DATES as DECEMBER_DATES, verified_chart_gap_sessions
from publish_review_research import validate_research
from publish_review_snapshot import validate_revision, validate_shortlists
from recovered_eod_quotes import DEFAULT_PIN_PATH, load_verified_recovered_quotes
from trend_birth_intelligence import all_points, load_months, point_from_snapshot
from validate_unified_review_bundle import identity


def read(path):
    return json.loads(path.read_bytes())


def expected_session(calendar, now):
    if (calendar.get("schemaVersion") != "xnys-eod-sessions-v1" or
            calendar.get("publicationGraceHours") != 4 or now.utcoffset() is None):
        raise ValueError("Invalid EOD calendar/policy")
    today = now.astimezone(timezone.utc).date().isoformat()
    if not calendar["validFrom"] <= today <= calendar["validThrough"]:
        raise ValueError("EOD calendar expired or outside supported range")
    sessions = calendar["sessions"]
    if not sessions or any(i and sessions[i - 1][0] >= row[0] for i, row in enumerate(sessions)):
        raise ValueError("EOD calendar unordered")
    due = [day for day, close in sessions
           if datetime.fromisoformat(close) + timedelta(hours=4) <= now]
    if not due:
        raise ValueError("No completed expected EOD session")
    return due[-1]


def verify_historical_continuity(closes, quotes, recovered, prior, day, calendar):
    missing = [session for session in closes if prior < session <= day and session not in quotes]
    originals = [session for session in missing if session < day and session in recovered]
    gaps = [session for session in missing if session not in originals]
    chart_evidence = []
    if any(session < day and session in DECEMBER_DATES for session in gaps):
        eligible = verified_chart_gap_sessions(calendar, day)
        chart_evidence = [session for session in gaps if session < day and session in eligible]
        gaps = [session for session in gaps if session not in chart_evidence]
    if gaps:
        raise ValueError("New EOD session gap: " + ", ".join(gaps))
    return originals, chart_evidence


def validate(directory, calendar, now, previous=None, require_research=False):
    expected = expected_session(calendar, now)
    publication = read(directory / "publication.json")
    validate_shortlists(directory, publication)
    raw = (directory / "latest.json").read_bytes()
    latest = json.loads(raw)
    source = latest.get("source") or {}
    run, day, sha = identity(source)
    closes = dict(calendar["sessions"])
    if day not in closes or datetime.fromisoformat(closes[day]) > now:
        raise ValueError("Source is not a completed XNYS session")
    if day < expected:
        raise ValueError(f"Stale EOD source: expected {expected}, received {day}")
    if (publication.get("runId"), publication.get("sessionDate"),
            publication.get("unifiedManifestSha256")) != (run, day, sha):
        raise ValueError("Publication/source identity mismatch")
    if publication.get("sha256") != hashlib.sha256(raw).hexdigest():
        raise ValueError("Publication content digest mismatch")
    if identity(read(directory / "kell-latest.json").get("source") or {}) != (run, day, sha):
        raise ValueError("Kell source identity mismatch")
    points = all_points(load_months(directory / "trend-birth-ticker-history"))
    if not points or points[-1] != point_from_snapshot(latest):
        raise ValueError("Current stage archive differs from Review")
    quotes = load_prices(directory / "trend-birth-price-history")
    if quotes.get(day) != extract(latest, points[-1]):
        raise ValueError("Current EOD quote archive differs from Review")
    point = quotes[day]
    expected_quotes = point["expectedEvaluated"]
    if not expected_quotes or point["priceCount"] / expected_quotes < 0.99:
        raise ValueError("Current evaluated-ticker price coverage below 99%")
    # This separate evidence may establish an original Unified quote session.
    # It never enters observed stage/close archives or the outcome statistics,
    # and cannot replace any of the current-session checks above.
    recovered = load_verified_recovered_quotes(
        directory / "recovered-eod-quotes", DEFAULT_PIN_PATH,
        calendar=calendar, as_of=day,
    )
    used_recovery = []
    used_chart_recovery = []
    if previous:
        prior = previous["sessionDate"]
        validate_revision(previous, day, run)
        used_recovery, used_chart_recovery = verify_historical_continuity(
            closes, quotes, recovered, prior, day, calendar,
        )
    internals = read(directory / "trend-birth-market-internals.json")
    composite = read(directory / "trend-birth-composite-backtest.json")
    forward = read(directory / "trend-birth-stage-forward.json")
    if (internals.get("latestSessionDate"), internals.get("latestRunId")) != (day, run):
        raise ValueError("Market internals source mismatch")
    if (composite.get("latestActual") or {}).get("sessionDate") != day or not composite.get("actualHistory"):
        raise ValueError("Composite EOD mismatch")
    if any(composite["actualHistory"][-1].get(key) != composite["latestActual"].get(key)
           for key in ("sessionDate", "score")):
        raise ValueError("Composite latest/history mismatch")
    if forward.get("asOf") != day or forward.get("exchangeSessions", [None])[-1] != day:
        raise ValueError("Forward EOD/calendar mismatch")
    if require_research or "research" in publication:
        validate_research(directory, publication)
    return {"status": "ok", "sessionDate": day, "runId": run,
            "expectedSessionDate": expected, "priceCount": point["priceCount"],
            "expectedEvaluated": expected_quotes, "minimumPriceCoveragePct": 99,
            "recoveredQuoteSessions": used_recovery,
            "recoveredQuoteScope": "unified-as-published",
            "laterChartEvidenceSessions": used_chart_recovery,
            "laterChartEvidenceScope": "later-unified-chart-closes-not-original-session-output",
            "historicalStageGapsUnchanged": True,
            "checkedAt": now.isoformat()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path("lab/data"))
    parser.add_argument("--calendar", type=Path, default=Path("lab/data/exchange-sessions-v1.json"))
    parser.add_argument("--previous-publication", type=Path)
    parser.add_argument("--require-research", action="store_true")
    parser.add_argument("--now", help="Explicit aware timestamp for reproducible offline tests")
    args = parser.parse_args()
    now = datetime.fromisoformat(args.now) if args.now else datetime.now(timezone.utc)
    print(json.dumps(validate(args.directory, read(args.calendar), now,
                              read(args.previous_publication) if args.previous_publication else None,
                              args.require_research)))


if __name__ == "__main__":
    main()
