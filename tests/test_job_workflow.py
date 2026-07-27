import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURE = REPO_ROOT / "tests/fixtures/synthetic_fullstack_intern_hcmc.md"
TOOL = REPO_ROOT / "tools/job_workflow.py"

sys.path.insert(0, str(REPO_ROOT / "tools"))
import job_workflow  # noqa: E402


class VietnamWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = FIXTURE.read_text(encoding="utf-8")

    def test_fixture_is_clearly_synthetic(self):
        self.assertIn("SYNTHETIC TEST DATA", self.text)
        self.assertIn("NOT A REAL OPEN VACANCY", self.text)
        self.assertIn("fictional", self.text.lower())

    def test_dry_run_passes_longs_hard_gates_and_recommends_apply(self):
        result = job_workflow.run_pipeline(self.text)
        self.assertFalse(result["persisted"])
        self.assertFalse(result["source_url_required"])
        self.assertTrue(
            all(gate["result"] == "PASS" for gate in result["gates"].values()),
            result["gates"],
        )
        self.assertGreaterEqual(result["ranking"]["overall"], 75)
        self.assertEqual(result["ranking"]["verdict"], "Strong Fit")
        self.assertEqual(result["application"]["recommendation"], "apply")
        self.assertFalse(result["application"]["documents_created"])
        self.assertFalse(result["application"]["application_sent"])

    def test_dry_run_does_not_write_job_state(self):
        with tempfile.TemporaryDirectory() as directory:
            state_dir = Path(directory)
            job_workflow.run_pipeline(self.text, state_dir=state_dir)
            self.assertEqual(list(state_dir.iterdir()), [])

    def test_import_persists_raw_text_and_additive_seen_job_schema(self):
        with tempfile.TemporaryDirectory() as directory:
            state_dir = Path(directory)
            result = job_workflow.run_pipeline(
                self.text,
                persist=True,
                state_dir=state_dir,
            )
            raw_path = Path(result["local_state"]["posting_path"])
            seen_path = Path(result["local_state"]["seen_jobs_path"])
            self.assertEqual(raw_path.read_text(encoding="utf-8"), self.text.strip() + "\n")
            state = json.loads(seen_path.read_text(encoding="utf-8"))
            stored = state["seen"][result["record"]["key"]]
            self.assertEqual(stored["source"], "manual")
            self.assertIsNone(stored["url"])
            self.assertEqual(stored["posting_path"], raw_path.as_posix())

    def test_fixed_five_day_schedule_is_a_veto(self):
        text = self.text.replace(
            "Part-time, 3-4 working days per week",
            "Five fixed working days with no schedule flexibility",
        )
        result = job_workflow.run_pipeline(text)
        self.assertEqual(result["gates"]["schedule_3_to_4_days"]["result"], "FAIL")
        self.assertEqual(result["application"]["recommendation"], "skip")

    def test_early_nonnegotiable_start_is_a_veto(self):
        text = self.text.replace("Start: August 2026", "Start: June 2026")
        result = job_workflow.run_pipeline(text)
        self.assertEqual(result["gates"]["start_august_2026"]["result"], "FAIL")
        self.assertEqual(result["application"]["recommendation"], "skip")

    def test_cli_json_dry_run_is_non_persisting(self):
        completed = subprocess.run(
            [sys.executable, str(TOOL), "dry-run", "--file", str(FIXTURE), "--json"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        output = json.loads(completed.stdout)
        self.assertFalse(output["persisted"])
        self.assertEqual(output["ranking"]["rank"], 1)


if __name__ == "__main__":
    unittest.main()
