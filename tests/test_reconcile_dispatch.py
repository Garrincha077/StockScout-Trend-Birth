"""Fail-closed tests for production Review Lab dispatch."""
import base64
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import reconcile_trend_birth_publication as rec

DAY = "2026-11-27"
RUN = "2026-11-27-eod-46102672662-1"
OLD = "2026-11-20-eod-44857076021-1"


class ReconcileDispatchTests(unittest.TestCase):
    @patch.object(rec, "TOKEN", "redacted-test-token")
    def test_dispatch_is_explicit_and_exactly_once(self):
        response = MagicMock()
        response.status = 204
        response.__enter__.return_value = response
        with patch.object(rec.urllib.request, "urlopen", return_value=response) as open_url:
            rec.dispatch_publisher()
        request = open_url.call_args.args[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertTrue(request.full_url.endswith("/unified-review-grid-lab.yml/dispatches"))
        self.assertEqual(json.loads(request.data)["ref"], rec.BRANCH)

    def test_existing_in_progress_review_prevents_any_write_or_dispatch(self):
        with (patch.object(rec, "verify_unified", return_value=(DAY, RUN, 46102672662)),
              patch.object(rec, "contents", return_value=(json.dumps({"sessionDate": "2026-11-20"}), "sha")),
              patch.object(rec, "github", return_value={"workflow_runs": [
                  {"status": "in_progress", "head_branch": rec.BRANCH, "html_url": "https://example.invalid/run"}
              ]}) as github,
              patch.object(rec, "dispatch_publisher") as dispatch):
            rec.reconcile()
        self.assertEqual(github.call_count, 1)
        dispatch.assert_not_called()

    def test_existing_exact_activation_never_retriggers(self):
        prior = {"sessionDate": "2026-11-20", "runId": OLD}
        marker = f"unified-recovery 2026-11-30T09:00:00Z session={DAY} activation={RUN} source-run=46102672662"
        with (patch.object(rec, "verify_unified", return_value=(DAY, RUN, 46102672662)),
              patch.object(rec, "contents", side_effect=[(json.dumps(prior), "sha"), (marker, "sha")]),
              patch.object(rec, "github", return_value={"workflow_runs": []}),
              patch.object(rec, "dispatch_publisher") as dispatch,
              self.assertRaisesRegex(RuntimeError, "exact activation was already requested")):
            rec.reconcile()
        dispatch.assert_not_called()

    def test_new_verified_activation_dispatches_and_records_marker(self):
        prior = {"sessionDate": "2026-11-20", "runId": OLD}
        with (patch.object(rec, "verify_unified", return_value=(DAY, RUN, 46102672662)),
              patch.object(rec, "contents", side_effect=[(json.dumps(prior), "sha"), ("prior\n", "trigger")]),
              patch.object(rec, "github", side_effect=[
                  {"workflow_runs": []}, {"commit": {"sha": "newsha"}}
              ]) as github,
              patch.object(rec, "dispatch_publisher") as dispatch):
            rec.reconcile()
        dispatch.assert_called_once()
        write = github.call_args.kwargs["data"]
        new_content = base64.b64decode(write["content"]).decode()
        self.assertIn(f"session={DAY} activation={RUN}", new_content)
        self.assertIn("prior\n", new_content)


if __name__ == "__main__":
    unittest.main()
