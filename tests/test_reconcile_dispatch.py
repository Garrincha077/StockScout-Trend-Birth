"""Offline contracts for exact, fail-closed production Review Lab dispatch."""
import base64
from contextlib import contextmanager
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import reconcile_trend_birth_publication as rec

DAY = "2026-11-27"
RUN = "2026-11-27-eod-46102672662-1"
DIGEST = "a" * 64
TARGET = {"sessionDate": DAY, "runId": RUN, "unifiedManifestSha256": DIGEST}
OLD = {"sessionDate": "2026-11-20", "runId": "2026-11-20-eod-44857076021-1"}


def marker(run=RUN, digest=DIGEST, extra="dispatch=pending"):
    return (f"unified-recovery 2026-11-30T09:00:00Z session={DAY} "
            f"activation={run} manifest={digest} {extra}\n")


@contextmanager
def fixture(publication=None, existing="prior\n", runs=None):
    """A durable fake trigger lets a second invocation observe the first write."""
    state = SimpleNamespace(marker=existing, writes=[], events=[])

    def contents(path):
        if path == rec.PUB_PATH:
            return json.dumps(OLD if publication is None else publication), "publication-sha"
        if path == rec.TRIGGER_PATH:
            return state.marker, "trigger-sha"
        raise AssertionError(f"Unexpected contents read: {path}")

    def github(path, *, method="GET", data=None):
        if method == "GET":
            if f"/actions/workflows/{rec.PUBLISHER_WORKFLOW}/runs?" not in path:
                raise AssertionError(f"Unexpected run lookup: {path}")
            return {"workflow_runs": runs or []}
        if method != "PUT" or path != f"/repos/{rec.REPO}/contents/{rec.TRIGGER_PATH}":
            raise AssertionError(f"Unexpected mutation: {method} {path}")
        state.events.append("reserve")
        state.writes.append(data)
        state.marker = base64.b64decode(data["content"]).decode()
        return {"commit": {"sha": "reservation-sha"}}

    def dispatch():
        state.events.append("dispatch")

    with (
        patch.object(rec, "verify_unified", return_value=TARGET) as verify,
        patch.object(rec, "contents", side_effect=contents),
        patch.object(rec, "github", side_effect=github) as api,
        patch.object(rec, "dispatch_publisher", side_effect=dispatch) as post,
    ):
        state.verify, state.api, state.dispatch = verify, api, post
        yield state


def successful_jobs():
    return [{"name": name, "conclusion": "success",
             "steps": [{"name": step, "conclusion": "success"}]}
            for name, step in (
                ("deploy-pages / smoke", "Verify exact remote run and every mode hash"),
                ("verify-notify", "Deliver five resumable Telegram series"),
            )]


class ReconcileDispatchTests(unittest.TestCase):
    @patch.object(rec, "TOKEN", "test-token")
    def test_dispatch_is_one_post_to_existing_production_publisher(self):
        response = MagicMock()
        response.status = 204
        response.__enter__.return_value = response
        with patch.object(rec.urllib.request, "urlopen", return_value=response) as open_url:
            rec.dispatch_publisher()
        open_url.assert_called_once()
        request = open_url.call_args.args[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertTrue(request.full_url.endswith("/unified-review-grid-lab.yml/dispatches"))
        self.assertEqual(json.loads(request.data), {"ref": rec.BRANCH})

    @patch.object(rec, "TOKEN", "")
    def test_missing_token_never_attempts_dispatch(self):
        with patch.object(rec.urllib.request, "urlopen") as open_url:
            with self.assertRaisesRegex(RuntimeError, "GH_TOKEN required"):
                rec.dispatch_publisher()
        open_url.assert_not_called()

    def test_exact_matching_publication_is_noop(self):
        with fixture(publication=TARGET) as state:
            rec.reconcile()
        state.api.assert_not_called()
        state.dispatch.assert_not_called()

    def test_changed_manifest_for_same_run_requires_publication(self):
        with fixture(publication={**TARGET, "unifiedManifestSha256": "b" * 64}) as state:
            rec.reconcile()
        state.dispatch.assert_called_once()
        self.assertIn(f"manifest={DIGEST}", state.marker)

    def test_existing_in_progress_publisher_prevents_write_or_dispatch(self):
        for status in ("queued", "in_progress", "waiting"):
            with self.subTest(status=status), fixture(runs=[{
                "status": status, "head_branch": rec.BRANCH,
                "html_url": "https://example.invalid/run",
            }]) as state:
                rec.reconcile()
                self.assertEqual(state.api.call_count, 1)
                self.assertEqual(state.writes, [])
                state.dispatch.assert_not_called()

    def test_existing_exact_activation_never_retriggers(self):
        for extra in ("dispatch=pending", "publisher=81", ""):
            with self.subTest(extra=extra), fixture(existing=marker(extra=extra)) as state:
                with self.assertRaisesRegex(RuntimeError, "BLOCKED.*pending or prior dispatch"):
                    rec.reconcile()
                self.assertEqual(state.writes, [])
                state.dispatch.assert_not_called()

    def test_all_known_legacy_markers_block_unproven_replay(self):
        suffixes = (
            "",
            " source-run=46102672662",
            f" activation={RUN} source-run=46102672662",
        )
        for suffix in suffixes:
            existing = f"unified-recovery 2026-11-28T09:00:00Z session={DAY}{suffix}\n"
            with self.subTest(suffix=suffix), fixture(existing=existing) as state:
                with self.assertRaisesRegex(RuntimeError, "BLOCKED.*legacy"):
                    rec.reconcile()
                self.assertEqual(state.writes, [])
                state.dispatch.assert_not_called()

    def test_previous_exact_marker_does_not_block_a_distinct_activation(self):
        for existing in (marker(digest="b" * 64), marker(run=DAY + "-eod-46102672661-1")):
            with self.subTest(existing=existing), fixture(existing=existing) as state:
                rec.reconcile()
                state.dispatch.assert_called_once()
                self.assertTrue(state.marker.startswith(existing))

    def test_new_activation_is_reserved_before_dispatch_and_preserves_history(self):
        with fixture(existing="prior\n") as state:
            rec.reconcile()
        self.assertEqual(state.events, ["reserve", "dispatch"])
        self.assertEqual(len(state.writes), 1)
        self.assertTrue(state.marker.startswith("prior\n"))
        self.assertIn(f"session={DAY} activation={RUN} manifest={DIGEST} dispatch=pending", state.marker)
        self.assertEqual(state.writes[0]["sha"], "trigger-sha")
        self.assertEqual(state.writes[0]["branch"], rec.BRANCH)

    def test_reservation_write_failure_never_dispatches(self):
        with fixture() as state:
            state.api.side_effect = [{"workflow_runs": []}, RuntimeError("write failed")]
            with self.assertRaisesRegex(RuntimeError, "write failed"):
                rec.reconcile()
            state.dispatch.assert_not_called()

    def test_ambiguous_dispatch_retains_reservation_and_blocks_next_invocation(self):
        with fixture() as state:
            state.dispatch.side_effect = TimeoutError("response not received")
            with self.assertRaisesRegex(RuntimeError, "BLOCKED.*pending reservation retained"):
                rec.reconcile()
            self.assertIn("dispatch=pending", state.marker)
            with self.assertRaisesRegex(RuntimeError, "BLOCKED.*pending or prior dispatch"):
                rec.reconcile()
            state.dispatch.assert_called_once()
            self.assertEqual(len(state.writes), 1)

    def test_accepted_dispatch_without_publication_is_not_repeated(self):
        with fixture() as state:
            rec.reconcile()
            with self.assertRaisesRegex(RuntimeError, "BLOCKED.*pending or prior dispatch"):
                rec.reconcile()
            state.dispatch.assert_called_once()
            self.assertEqual(len(state.writes), 1)

    def test_successful_publication_resolves_an_existing_pending_reservation(self):
        with fixture(publication=TARGET, existing=marker()) as state:
            rec.reconcile()
        state.api.assert_not_called()
        state.dispatch.assert_not_called()

    def test_activation_or_digest_change_before_reservation_prevents_dispatch(self):
        for changed in ({**TARGET, "runId": DAY + "-eod-46102672662-2"},
                        {**TARGET, "unifiedManifestSha256": "b" * 64}):
            with self.subTest(changed=changed), fixture() as state:
                state.verify.side_effect = [TARGET, changed]
                with self.assertRaisesRegex(RuntimeError, "activation changed"):
                    rec.reconcile()
                self.assertEqual(state.writes, [])
                state.dispatch.assert_not_called()

    def test_newer_session_run_or_attempt_is_never_rolled_back(self):
        newer = (
            {"sessionDate": "2026-11-30", "runId": "2026-11-30-eod-47000000000-1"},
            {"sessionDate": DAY, "runId": DAY + "-eod-46102672662-2"},
            {"sessionDate": DAY, "runId": DAY + "-eod-46102672663-1"},
        )
        for publication in newer:
            with self.subTest(publication=publication), fixture(publication=publication) as state:
                with self.assertRaisesRegex(RuntimeError, "Refusing to roll back"):
                    rec.reconcile()
                state.api.assert_not_called()
                state.dispatch.assert_not_called()

    def test_corrected_later_attempt_can_be_requested(self):
        corrected = {**TARGET, "runId": DAY + "-eod-46102672662-2"}
        with fixture(publication=TARGET, existing=marker()) as state:
            state.verify.return_value = corrected
            rec.reconcile()
        state.dispatch.assert_called_once()
        self.assertIn("activation=" + corrected["runId"], state.marker)


class UpstreamVerificationTests(unittest.TestCase):
    def test_verifies_exact_attempt_jobs_with_authenticated_api(self):
        run = {"status": "completed", "conclusion": "success", "head_branch": "main", "run_attempt": 1}
        with (patch.object(rec, "read_target", return_value=TARGET),
              patch.object(rec, "github", side_effect=[run, {"jobs": successful_jobs()}]) as api):
            self.assertEqual(rec.verify_unified(), TARGET)
        self.assertEqual(api.call_args_list[1].args[0],
                         f"/repos/{rec.UPSTREAM}/actions/runs/46102672662/attempts/1/jobs?per_page=100")

    def test_mismatched_attempt_is_rejected_before_jobs_are_used(self):
        run = {"status": "completed", "conclusion": "success", "head_branch": "main", "run_attempt": 2}
        with (patch.object(rec, "read_target", return_value=TARGET),
              patch.object(rec, "github", return_value=run) as api):
            with self.assertRaisesRegex(RuntimeError, "not complete and successful"):
                rec.verify_unified()
        api.assert_called_once()

    def test_mode_hash_or_source_validation_failure_prevents_any_actions_read(self):
        with (patch.object(rec, "read_target", side_effect=ValueError("Unified mode hash mismatch")),
              patch.object(rec, "github") as api):
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                rec.verify_unified()
        api.assert_not_called()

    def test_missing_required_upstream_success_is_rejected(self):
        run = {"status": "completed", "conclusion": "success", "head_branch": "main", "run_attempt": 1}
        for jobs in (successful_jobs()[:1],
                     [{**job, "steps": []} for job in successful_jobs()],
                     [{**job, "conclusion": "failure"} for job in successful_jobs()]):
            with self.subTest(jobs=jobs), patch.object(rec, "read_target", return_value=TARGET):
                with patch.object(rec, "github", side_effect=[run, {"jobs": jobs}]):
                    with self.assertRaisesRegex(RuntimeError, "not SUCCESS"):
                        rec.verify_unified()


class WorkflowBoundaryTests(unittest.TestCase):
    def test_only_main_reconcile_job_has_write_permissions(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/trend-birth-publication-reconcile.yml").read_text()
        before_reconcile, reconcile = workflow.split("\n  reconcile:\n", 1)
        self.assertIn("permissions:\n  contents: read\n", before_reconcile)
        self.assertNotIn("contents: write", before_reconcile)
        self.assertNotIn("actions: write", before_reconcile)
        self.assertIn("if: github.ref == 'refs/heads/main' && (github.event_name == 'schedule' || github.event_name == 'workflow_dispatch')", reconcile)
        self.assertIn("permissions:\n      contents: write\n      actions: write", reconcile)
        self.assertIn("python -m pip install -r requirements-refresh.lock", before_reconcile)
        self.assertIn("python -m pip install -r requirements-refresh.lock", reconcile)
        self.assertNotIn("TELEGRAM_BOT_TOKEN", workflow)
        self.assertNotIn("--send", workflow)


if __name__ == "__main__":
    unittest.main()
