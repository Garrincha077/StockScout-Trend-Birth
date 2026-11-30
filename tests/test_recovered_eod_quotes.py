import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from archive_trend_birth_closes import extract, load_prices
from recovered_eod_quotes import (
    PINS_SCHEMA, SCHEMA, SEMANTICS, SCOPE, load_verified_recovered_quotes,
)
from trend_birth_intelligence import point_from_snapshot
import validate_eod_publication as gate


DAYS = ["2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25", "2026-11-27", "2026-11-30"]
CALENDAR = {
    "schemaVersion": "xnys-eod-sessions-v1", "publicationGraceHours": 4,
    "validFrom": "2026-01-01", "validThrough": "2026-12-31",
    "sessions": [[day, day + "T21:00:00+00:00"] for day in DAYS],
}


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def source(day):
    workflow_id = 1000 + int(day[-2:])
    return {
        "repository": "Garrincha077/StockScout-Unified",
        "workflowRunId": workflow_id, "headSha": "a" * 40,
        "artifactId": workflow_id + 100, "artifactName": "github-pages",
        "artifactSize": 123456, "artifactDigest": "sha256:" + "b" * 64,
        "unifiedManifestSha256": "c" * 64,
    }


def record(day):
    origin = source(day)
    return {
        "schemaVersion": SCHEMA, "scope": SCOPE, "sessionDate": day,
        "runId": f"{day}-eod-{origin['workflowRunId']}-1", "source": origin,
        "recovery": {"observedByTrendBirthOnSession": False, "semantics": SEMANTICS},
        "priceCount": 3, "prices": {"AAA": 10.5, "BRK.B": 20, "BF-B": 30.5},
        "excludedTickers": {},
    }


class EvidenceFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.recovered = self.root / "recovered-eod-quotes"
        self.recovered.mkdir()
        self.pin_path = self.root / "pins.json"
        self.pins = {"schemaVersion": PINS_SCHEMA, "sources": []}

    def write(self, evidence, *, raw=None):
        raw = encoded(evidence) if raw is None else raw
        day = evidence["sessionDate"]
        (self.recovered / (day + ".json")).write_bytes(raw)
        pin = {key: copy.deepcopy(evidence[key]) for key in ("sessionDate", "runId", "source")}
        pin["quoteFileSha256"] = hashlib.sha256(raw).hexdigest()
        self.pins["sources"] = [p for p in self.pins["sources"] if p["sessionDate"] != day] + [pin]
        self.pin_path.write_bytes(encoded(self.pins))

    def load(self, as_of="2026-11-27"):
        return load_verified_recovered_quotes(
            self.recovered, self.pin_path, calendar=CALENDAR, as_of=as_of,
        )


class RecoveredQuoteValidationTests(EvidenceFixture):
    def test_verified_raw_quotes_keep_their_limited_scope(self):
        evidence = record(DAYS[1])
        self.write(evidence)
        actual = self.load()[DAYS[1]]
        self.assertEqual(actual, evidence)
        self.assertFalse(actual["recovery"]["observedByTrendBirthOnSession"])
        self.assertNotIn("expectedEvaluated", actual)
        self.assertNotIn("stages", actual)
        self.assertEqual(actual["scope"], "unified-as-published")

    def test_changed_price_bytes_fail_even_when_identity_is_unchanged(self):
        evidence = record(DAYS[1])
        self.write(evidence)
        evidence["prices"]["AAA"] += 0.01
        (self.recovered / (DAYS[1] + ".json")).write_bytes(encoded(evidence))
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self.load()

    def test_unpinned_record_and_missing_pin_file_are_rejected(self):
        self.write(record(DAYS[1]))
        self.pin_path.unlink()
        with self.assertRaisesRegex(ValueError, "pins absent"):
            self.load()
        self.pin_path.write_bytes(encoded({"schemaVersion": PINS_SCHEMA, "sources": []}))
        with self.assertRaisesRegex(ValueError, "unpinned session"):
            self.load()

    def test_source_identity_is_compared_with_its_pin(self):
        evidence = record(DAYS[1])
        self.write(evidence)
        evidence["source"]["unifiedManifestSha256"] = "d" * 64
        raw = encoded(evidence)
        (self.recovered / (DAYS[1] + ".json")).write_bytes(raw)
        self.pins["sources"][0]["quoteFileSha256"] = hashlib.sha256(raw).hexdigest()
        self.pin_path.write_bytes(encoded(self.pins))
        with self.assertRaisesRegex(ValueError, "source pin mismatch"):
            self.load()

    def test_wrong_day_run_attempt_and_source_repository_cannot_be_pinned(self):
        changes = [
            ("runId", "2026-11-24-eod-1023-1"),
            ("runId", "2026-11-23-eod-1024-1"),
            ("runId", "2026-11-23-eod-1023-2"),
        ]
        for key, value in changes:
            with self.subTest(value=value):
                evidence = record(DAYS[1])
                evidence[key] = value
                self.write(evidence)
                with self.assertRaisesRegex(ValueError, "original attempt 1"):
                    self.load()
        evidence = record(DAYS[1])
        evidence["source"]["repository"] = "Garrincha077/StockScout-Trend-Birth"
        self.write(evidence)
        with self.assertRaisesRegex(ValueError, "source identity"):
            self.load()

    def test_future_and_nonexchange_sessions_fail_closed(self):
        for day in ("2026-11-30", "2026-11-26"):
            with self.subTest(day=day):
                self.write(record(day))
                with self.assertRaisesRegex(ValueError, "future or non-exchange"):
                    self.load()
                (self.recovered / (day + ".json")).unlink()

    def test_fake_stages_owner_membership_and_evaluated_counts_are_rejected(self):
        for key, value in (
            ("stages", {"AAA": [4, 0]}), ("expectedEvaluated", 3),
            ("trackedMembershipExactOnRecoveredSession", True),
        ):
            with self.subTest(key=key):
                evidence = record(DAYS[1])
                evidence[key] = value
                self.write(evidence)
                with self.assertRaisesRegex(ValueError, "record schema"):
                    self.load()
        evidence = record(DAYS[1])
        evidence["scope"] = "unified-plus-tracked-watchlist"
        self.write(evidence)
        with self.assertRaisesRegex(ValueError, "scope/schema"):
            self.load()
        evidence = record(DAYS[1])
        evidence["recovery"]["observedByTrendBirthOnSession"] = True
        self.write(evidence)
        with self.assertRaisesRegex(ValueError, "must not claim"):
            self.load()

    def test_price_type_finiteness_and_count_integrity(self):
        for value in (True, False, None, "10.5", 0, -1, 10 ** 400, float("inf"), float("nan")):
            with self.subTest(price=value):
                evidence = record(DAYS[1])
                evidence["prices"]["AAA"] = value
                self.write(evidence)
                with self.assertRaises(ValueError):
                    self.load()
        for count in (True, 3.0, 2, 0):
            with self.subTest(count=count):
                evidence = record(DAYS[1])
                evidence["priceCount"] = count
                self.write(evidence)
                with self.assertRaisesRegex(ValueError, "count"):
                    self.load()

    def test_ticker_and_exclusion_integrity(self):
        for ticker in ("aaa", " AAA", "AAA/BBB", "", "AAA\n"):
            with self.subTest(ticker=ticker):
                evidence = record(DAYS[1])
                evidence["prices"][ticker] = evidence["prices"].pop("AAA")
                self.write(evidence)
                with self.assertRaisesRegex(ValueError, "uppercase symbol"):
                    self.load()
        for exclusions, reason in (({"AAA": "missing"}, "overlap"),
                                   ({"ZZZ": " "}, "reason"),
                                   ({"ZZZ": []}, "reason"),
                                   ({"ZZZ": "missing"}, "coverage below 99%")):
            with self.subTest(exclusions=exclusions):
                evidence = record(DAYS[1])
                evidence["excludedTickers"] = exclusions
                self.write(evidence)
                with self.assertRaisesRegex(ValueError, reason):
                    self.load()

    def test_duplicate_json_keys_and_duplicate_pin_sessions_are_rejected(self):
        evidence = record(DAYS[1])
        raw = encoded(evidence).replace(b'"AAA":10.5', b'"AAA":10.5,"AAA":99')
        self.write(evidence, raw=raw)
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            self.load()
        self.write(evidence)
        self.pins["sources"].append(copy.deepcopy(self.pins["sources"][0]))
        self.pin_path.write_bytes(encoded(self.pins))
        with self.assertRaisesRegex(ValueError, "duplicate source session"):
            self.load()


def observation(day, *, missing_price=False):
    symbols = ["AAA", "BBB"] if missing_price else ["AAA"]
    return {
        "source": {"sessionDate": day, "runId": f"{day}-eod-9000-1",
                   "unifiedManifestSha256": "d" * 64},
        "trendBirthRadar": {
            "schemaVersion": "trend-birth-radar-v1", "scope": "unified-plus-tracked-watchlist",
            "evaluatedCount": len(symbols), "unavailableCount": 0,
            "stageCounts": {str(i): len(symbols) if i == 0 else 0 for i in range(5)},
        },
        "trendBirthCandidateIndex": [
            {"ticker": ticker, "metrics": {"price": 10 if ticker == "AAA" else None},
             "trendBirth": {"available": True, "stage": 0, "checks": {}, "barDate": day}}
            for ticker in symbols
        ],
    }


class RecoveredQuoteGateTests(EvidenceFixture):
    def setUp(self):
        super().setUp()
        self.now = datetime.fromisoformat("2026-11-28T12:00:00+00:00")
        self.previous = {"sessionDate": DAYS[0], "runId": f"{DAYS[0]}-eod-9000-1"}
        self.bundle()
        for day in DAYS[1:5]:
            self.write(record(day))

    def put(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(encoded(value))

    def bundle(self, *, missing_price=False):
        snapshots = [observation(DAYS[0]), observation(DAYS[4], missing_price=missing_price)]
        points = [point_from_snapshot(snapshot) for snapshot in snapshots]
        self.put("latest.json", snapshots[-1])
        self.put("publication.json", {
            **snapshots[-1]["source"],
            "sha256": hashlib.sha256(encoded(snapshots[-1])).hexdigest(),
        })
        self.put("kell-latest.json", {"source": snapshots[-1]["source"]})
        self.put("trend-birth-ticker-history/2026-11.json", {
            "schemaVersion": "trend-birth-ticker-month-v1", "scope": "unified-plus-tracked-watchlist",
            "month": "2026-11", "sessions": points,
        })
        self.put("trend-birth-price-history/2026-11.json", {
            "schemaVersion": "trend-birth-close-month-v1", "scope": "unified-plus-tracked-watchlist",
            "month": "2026-11", "sessions": [extract(snapshot, point) for snapshot, point in zip(snapshots, points)],
        })
        self.put("trend-birth-market-internals.json", {
            "latestSessionDate": DAYS[4], "latestRunId": snapshots[-1]["source"]["runId"],
        })
        self.put("trend-birth-composite-backtest.json", {
            "latestActual": {"sessionDate": DAYS[4], "score": 50},
            "actualHistory": [{"sessionDate": DAYS[4], "score": 50}],
        })
        self.put("trend-birth-stage-forward.json", {
            "asOf": DAYS[4], "exchangeSessions": DAYS[:5],
            "dataQuality": {"missingExchangeSessions": DAYS[1:4]},
        })

    def validate(self):
        with patch.object(gate, "DEFAULT_PIN_PATH", self.pin_path):
            return gate.validate(self.root, CALENDAR, self.now, self.previous)

    def test_verified_evidence_bridges_only_operational_gap_and_changes_no_archives(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*.json")}
        result = self.validate()
        self.assertEqual(result["recoveredQuoteSessions"], DAYS[1:4])
        self.assertEqual(result["recoveredQuoteScope"], "unified-as-published")
        self.assertTrue(result["historicalStageGapsUnchanged"])
        self.assertEqual(result["minimumPriceCoveragePct"], 99)
        self.assertEqual(set(load_prices(self.root / "trend-birth-price-history")), {DAYS[0], DAYS[4]})
        self.assertEqual(before, {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*.json")})
        statistics = json.loads((self.root / "trend-birth-stage-forward.json").read_bytes())
        self.assertEqual(statistics["dataQuality"]["missingExchangeSessions"], DAYS[1:4])

    def test_missing_original_evidence_still_triggers_new_eod_gap(self):
        (self.recovered / (DAYS[2] + ".json")).unlink()
        with self.assertRaisesRegex(ValueError, "New EOD session gap: 2026-11-24"):
            self.validate()

    def test_current_recovery_record_cannot_replace_current_observed_quotes(self):
        path = self.root / "trend-birth-price-history/2026-11.json"
        prices = json.loads(path.read_bytes())
        prices["sessions"] = prices["sessions"][:1]
        path.write_bytes(encoded(prices))
        with self.assertRaisesRegex(ValueError, "Current EOD quote archive differs"):
            self.validate()

    def test_recovery_cannot_bypass_current_99_percent_coverage(self):
        self.bundle(missing_price=True)
        with self.assertRaisesRegex(ValueError, "coverage below 99%"):
            self.validate()

    def test_recovery_cannot_bypass_current_identity_or_content_digest(self):
        path = self.root / "publication.json"
        for key, value, message in (("runId", "wrong-run", "identity mismatch"),
                                    ("sha256", "e" * 64, "content digest mismatch")):
            with self.subTest(key=key):
                self.bundle()
                publication = json.loads(path.read_bytes())
                publication[key] = value
                path.write_bytes(encoded(publication))
                with self.assertRaisesRegex(ValueError, message):
                    self.validate()

    def test_future_evidence_and_stale_current_publication_still_fail(self):
        self.write(record(DAYS[5]))
        with self.assertRaisesRegex(ValueError, "future or non-exchange"):
            self.validate()
        self.now = datetime.fromisoformat("2026-12-01T12:00:00+00:00")
        with self.assertRaisesRegex(ValueError, "Stale EOD source"):
            self.validate()

    def test_corrupted_recovery_is_rejected_without_weakening_gap_guard(self):
        path = self.recovered / (DAYS[1] + ".json")
        path.write_bytes(path.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self.validate()


if __name__ == "__main__":
    unittest.main()
