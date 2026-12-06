"""Strict one-incident chart-close evidence, never observed Trend Birth history."""
import hashlib
from pathlib import Path

from recovered_eod_quotes import _decode, _valid_price, _TICKER

DATES = ("2026-12-02", "2026-12-03")
SOURCE_DAY = "2026-12-04"
RUN = "2026-12-04-eod-47470569306-1"
SOURCE = {
    "repository": "Garrincha077/StockScout-Unified",
    "artifactName": "github-pages",
    "artifactId": 15914291595,
    "artifactSize": 161791400,
    "artifactDigest": "sha256:662618595a8e8cbe216af476169e9f4efdd95d1e9840649c28a20cb27101dd39",
    "workflowRunId": 47470569306,
    "headSha": "df7b7415d67c113fdde1632bfbc9ab42edd57ba8",
    "unifiedManifestSha256": "f4deac9c9220e39553d726241b18c6e09919cc2ec181ec46eecebea4379dbe3a",
}
EVIDENCE_SHA256 = "f3b6445628885bda149a21e97627d9ccdcca0942d6509dc963dacc54bef577b3"
EVIDENCE_PATH = Path(__file__).resolve().parent / "data/december-gap-evidence.json"
SCOPE = "later-unified-chart-closes-not-original-session-output"


def verified_chart_gap_sessions(calendar: dict, as_of: str, path: Path = EVIDENCE_PATH) -> set[str]:
    """Only allow exact pinned 2/3 December recovery, as of source day or later."""
    if as_of < SOURCE_DAY:
        return set()
    sessions = {row[0] for row in calendar["sessions"]}
    if not {SOURCE_DAY, *DATES, as_of}.issubset(sessions):
        raise ValueError("December chart evidence must use verified exchange sessions")
    if not path.is_file() or path.is_symlink():
        raise ValueError("Pinned December chart evidence is missing or not a regular file")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EVIDENCE_SHA256:
        raise ValueError("December chart evidence digest mismatch")
    evidence = _decode(raw)
    if (evidence["schemaVersion"] != "trend-birth-later-unified-chart-gap-v1"
            or evidence["scope"] != SCOPE or evidence["source"] != SOURCE
            or evidence["sourceSessionDate"] != SOURCE_DAY or evidence["sourceRunId"] != RUN
            or evidence["observedByTrendBirthOnSession"] is not False
            or evidence["networkFallbacks"] != 0
            or evidence["sourceUniverseSize"] != 2618
            or set(evidence["sessions"]) != set(DATES)):
        raise ValueError("December chart evidence identity mismatch")
    universe = None
    for day in DATES:
        record = evidence["sessions"][day]
        prices = record["chartCloses"]
        # The verified frozen cohort is fully covered on both dates.
        if (record["excludedTickers"] != [] or len(prices) != 2618
                or any(not _TICKER.fullmatch(ticker) or not _valid_price(price)
                       for ticker, price in prices.items())
                or (universe is not None and prices.keys() != universe)):
            raise ValueError("December chart evidence coverage or quotes invalid: " + day)
        universe = prices.keys()
    return set(DATES)
