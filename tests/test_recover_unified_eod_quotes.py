"""Recovery must retain source identity and refuse hidden network fallbacks."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import recover_unified_eod_quotes as recovery


class Artifact:
    def __init__(self):
        self.files = {}

    def bytes(self, path):
        return self.files[path]

    def put(self, path, value):
        raw = recovery.canonical(value)
        self.files[path] = raw
        return hashlib.sha256(raw).hexdigest()


def fixture():
    pin = recovery.source_pin(recovery.SOURCE_ROWS[0])
    artifact = Artifact()
    root = {"sessionDate": pin["sessionDate"], "runId": pin["runId"],
            "status": "healthy", "modes": {}}
    for mode, price in (("bottom-fishing", 10), ("next", 11), ("ryan-original", 12)):
        base = f"data/modes/{mode}/"
        core = {"universe": [{"ticker": "ABC", "price": price}],
                "chartShards": {"ABC": "one.json"}}
        core_hash = artifact.put(base + "assets/core.json", core)
        artifact.put(base + "charts/one.json", {
            "ABC": [["2026-11-20", 10, 11, 9, 10, 100],
                    ["2026-11-23", 10, 12, 9, 11, 200]]})
        manifest = {key: root[key] for key in ("sessionDate", "runId", "status")}
        manifest["assets"] = {"core": {"path": "assets/core.json", "sha256": core_hash},
                              "charts": {"path": "charts"}}
        digest = artifact.put(base + "manifest.json", manifest)
        root["modes"][mode] = {"manifestPath": f"modes/{mode}/manifest.json",
                               "manifestSha256": digest}
    artifact.put("data/manifest.json", root)
    return artifact, pin


class RecoveryTests(unittest.TestCase):
    def test_real_mode_loading_is_offline_and_preserves_next_price(self):
        artifact, pin = fixture()
        with patch("urllib.request.urlopen", side_effect=AssertionError("network forbidden")):
            record, report = recovery.extract(artifact, pin)
        self.assertEqual(record["prices"], {"ABC": 11.0})
        self.assertEqual(record["priceCount"], 1)
        self.assertFalse(record["recovery"]["observedByTrendBirthOnSession"])
        self.assertEqual(record["scope"], "unified-as-published")
        self.assertNotIn("stages", record)
        self.assertNotIn("evaluatedCount", record)
        self.assertEqual(report["networkFallbacks"], 0)
        self.assertEqual(report["priceCoveragePct"], 100)

    def test_mode_hash_and_exact_root_run_are_required(self):
        artifact, pin = fixture()
        artifact.files["data/modes/next/manifest.json"] += b" "
        with self.assertRaisesRegex(ValueError, "manifest hash mismatch"):
            recovery.extract(artifact, pin)
        artifact, pin = fixture()
        root = json.loads(artifact.bytes("data/manifest.json"))
        root["runId"] = root["runId"][:-1] + "2"
        artifact.put("data/manifest.json", root)
        with self.assertRaisesRegex(ValueError, "root manifest identity"):
            recovery.extract(artifact, pin)

    def test_swallowed_remote_chart_request_still_fails_recovery(self):
        artifact, pin = fixture()
        path = "data/modes/next/manifest.json"
        manifest = json.loads(artifact.bytes(path))
        manifest["assets"]["charts"]["path"] = "https://prices.example/charts"
        digest = artifact.put(path, manifest)
        root = json.loads(artifact.bytes("data/manifest.json"))
        root["modes"]["next"]["manifestSha256"] = digest
        artifact.put("data/manifest.json", root)
        with patch("urllib.request.urlopen", side_effect=AssertionError("network forbidden")):
            with self.assertRaisesRegex(ValueError, "Unresolved archive requests"):
                recovery.extract(artifact, pin)

    def test_stale_missing_future_and_duplicate_quotes_cannot_count(self):
        self.assertEqual(recovery.price_for({}, [], "2026-11-23"),
                         (None, "missing_or_stale_archived_chart"))
        self.assertIsNone(recovery.price_for({"price": 11}, [["2026-11-20", 1, 1, 1, 1]],
                                             "2026-11-23")[0])
        for rows in ([['2026-11-24', 1, 1, 1, 1]],
                     [['2026-11-23', 1, 1, 1, 1]] * 2,
                     [['invalid', 1, 1, 1, 1]]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                recovery.price_for({"price": 11}, rows, "2026-11-23")

    def test_boolean_nonpositive_quote_and_missing_coverage_fail(self):
        rows = [["2026-11-23", 1, 1, 1, 1]]
        for value in (True, -1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                recovery.price_for({"price": value}, rows, "2026-11-23")
        artifact, pin = fixture()
        for mode in recovery.builder.MODES:
            artifact.put(f"data/modes/{mode}/charts/one.json", {"ABC": []})
        with self.assertRaisesRegex(ValueError, "coverage below 99%"):
            recovery.extract(artifact, pin)

    def test_original_zip_hash_and_no_conflicting_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "source.zip"
            path.write_bytes(b"changed artifact")
            with self.assertRaisesRegex(ValueError, "exact original artifact"):
                recovery.verify_zip(path, recovery.source_pin(recovery.SOURCE_ROWS[0]))
            output = Path(tmp) / "quote.json"
            recovery.write_exact(output, b"original")
            recovery.write_exact(output, b"original")
            with self.assertRaisesRegex(ValueError, "overwrite different evidence"):
                recovery.write_exact(output, b"different")
            self.assertEqual(output.read_bytes(), b"original")


if __name__ == "__main__":
    unittest.main()
