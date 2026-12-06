from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from december_gap_evidence import DATES, EVIDENCE_PATH, SOURCE_DAY, verified_chart_gap_sessions


from validate_eod_publication import verify_historical_continuity


class DecemberGapEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.calendar = {"sessions": [(day, None) for day in (*DATES, SOURCE_DAY, "2026-12-07")]}

    def test_pinned_chart_evidence_supports_only_the_two_gap_dates(self):
        self.assertEqual(verified_chart_gap_sessions(self.calendar, SOURCE_DAY), set(DATES))
        self.assertEqual(verified_chart_gap_sessions(self.calendar, "2026-12-07"), set(DATES))

    def test_evidence_does_not_exist_before_its_source_day(self):
        self.assertEqual(verified_chart_gap_sessions(self.calendar, DATES[1]), set())

    def test_missing_session_in_calendar_is_refused(self):
        with self.assertRaisesRegex(ValueError, "verified exchange sessions"):
            verified_chart_gap_sessions({"sessions": [(SOURCE_DAY, None)]}, SOURCE_DAY)

    def test_tampered_or_missing_evidence_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "evidence.json"
            with self.assertRaisesRegex(ValueError, "missing"):
                verified_chart_gap_sessions(self.calendar, SOURCE_DAY, path)
            path.write_bytes(EVIDENCE_PATH.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                verified_chart_gap_sessions(self.calendar, SOURCE_DAY, path)

    def test_publisher_reports_separate_provenance_without_filling_observed_quotes(self):
        closes = ["2026-12-01", *DATES, SOURCE_DAY]
        quotes = {SOURCE_DAY: {}}
        self.assertEqual(
            verify_historical_continuity(closes, quotes, {}, closes[0], SOURCE_DAY, self.calendar),
            ([], list(DATES)),
        )
        self.assertEqual(quotes, {SOURCE_DAY: {}})
        self.assertEqual(
            verify_historical_continuity(closes, quotes, {DATES[0]: {}}, closes[0], SOURCE_DAY, self.calendar),
            ([DATES[0]], [DATES[1]]),
        )
        with self.assertRaisesRegex(ValueError, "New EOD session gap: 2026-12-04"):
            verify_historical_continuity(closes, {}, {}, closes[0], SOURCE_DAY, self.calendar)

    def test_unrelated_missing_day_still_blocks(self):
        closes = [*DATES, SOURCE_DAY, "2026-12-07"]
        with self.assertRaisesRegex(ValueError, "New EOD session gap: 2026-12-04"):
            verify_historical_continuity(
                closes, {"2026-12-07": {}}, {}, "2026-12-01", "2026-12-07", self.calendar,
            )
