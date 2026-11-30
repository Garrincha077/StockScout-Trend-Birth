"""Run the recovery trial's actual baseline/gate commands against a local fixture."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(os.environ.get("TREND_RECOVERY_ROOT", Path(__file__).resolve().parents[1]))
WORKFLOW = ROOT / ".github/workflows/unified-review-grid-lab.yml"
RECOVERY_BRANCH = "feature/verified-eod-recovery-20261130"


def step(name):
    text = WORKFLOW.read_text()
    return text.split("      - name: " + name + "\n", 1)[1].split("      - name:", 1)[0]


def commands(name):
    body = step(name).split("        run: |\n", 1)[1]
    return "\n".join(line[10:] if line.startswith("          ") else line
                     for line in body.splitlines())


class RecoveryWorkflowTests(unittest.TestCase):
    def run_trial(self, *, reject=False):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "lab/data").mkdir(parents=True)
            (root / "scripts").mkdir()
            publication = root / "lab/data/publication.json"
            publication.write_text(json.dumps({"sessionDate": "2026-11-20"}))
            for args in (("init", "-q"), ("add", "."),
                         ("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                          "-c", "commit.gpgSign=false", "commit", "-qm", "original publication")):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)
            sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            env = {**os.environ, "GITHUB_SHA": sha, "RUNNER_TEMP": str(root / "temp")}
            # The baseline is the original checkout identity, even if local files
            # have been rewritten before this command is reached.
            publication.write_text(json.dumps({"sessionDate": "2026-11-27"}))
            subprocess.run(["bash", "-e", "-c", commands("Preserve previous publication for validation")],
                           cwd=root, env=env, check=True, capture_output=True, text=True)
            (root / "scripts/validate_eod_publication.py").write_text(
                "import argparse,json,sys\nfrom pathlib import Path\n"
                "p=argparse.ArgumentParser()\np.add_argument('--previous-publication',required=True)\n"
                "p.add_argument('--require-research',action='store_true',required=True)\na=p.parse_args()\n"
                "prior=json.loads(Path(a.previous_publication).read_text())\n"
                "current=json.loads(Path('lab/data/publication.json').read_text())\n"
                "assert prior['sessionDate']=='2026-11-20'\n"
                "assert current['sessionDate']=='2026-11-27'\n"
                "Path('validation-order').write_text('eod\\n')\n"
                "sys.exit(1 if Path('reject').exists() else 0)\n"
            )
            for name in ("publish_watchlist_snapshot", "publish_review_changes", "publish_review_spy"):
                (root / "scripts" / (name + ".py")).write_text(
                    "import sys\nfrom pathlib import Path\n"
                    "assert sys.argv[1:]==['--validate','--directory','lab/data']\n"
                    "with Path('validation-order').open('a') as f: f.write(" + repr(name + "\n") + ")\n"
                )
            if reject:
                (root / "reject").touch()
            result = subprocess.run(
                ["bash", "-e", "-c", commands("Validate complete EOD publication before publishing")],
                cwd=root, env=env, capture_output=True, text=True)
            return result, (root / "validation-order").read_text().splitlines()

    def test_original_pointer_reaches_gate_and_all_companions_validate(self):
        result, order = self.run_trial()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(order, ["eod", "publish_watchlist_snapshot", "publish_review_changes", "publish_review_spy"])

    def test_eod_failure_stops_before_other_validation_commands(self):
        result, order = self.run_trial(reject=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(order, ["eod"])

    def test_topic_trial_has_full_gate_without_publish_or_owner_sync(self):
        workflow = WORKFLOW.read_text()
        self.assertIn('      - "' + RECOVERY_BRANCH + '"', workflow.split("permissions:", 1)[0])
        capture = "      - name: Preserve previous publication for validation\n"
        build = "      - name: Build read-only snapshot from activated Unified public data\n"
        gate = "      - name: Validate complete EOD publication before publishing\n"
        publish = "      - name: Publish aligned Review + Kell data atomically\n"
        self.assertLess(workflow.index(capture), workflow.index(build))
        self.assertLess(workflow.index("      - name: Build research reports for the active snapshot\n"), workflow.index(gate))
        self.assertLess(workflow.index(gate), workflow.index(publish))
        self.assertNotIn("        if:", step("Validate complete EOD publication before publishing"))
        for name in ("Publish aligned Review + Kell data atomically",
                     "Sync owner watchlist into Trend Birth tracked input"):
            condition = step(name).split("        if:", 1)[1].splitlines()[0]
            self.assertNotIn(RECOVERY_BRANCH, condition)
            self.assertIn("refs/heads/feature/unified-review-grid-lab", condition)
        # Production must still re-read its newest previous pointer after fetch.
        publication = commands("Publish aligned Review + Kell data atomically")
        self.assertLess(publication.index('git fetch origin "$target_branch"'),
                        publication.index('git show origin/"$target_branch":lab/data/publication.json'))
        self.assertIn("--require-research --previous-publication /tmp/review-publication/previous-publication.json", publication)


if __name__ == "__main__":
    unittest.main()
