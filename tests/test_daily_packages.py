"""Synthetic offline regression tests; no provider or research acquisitions."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.check_daily_packages import git_blob, verify_source_ref, presentation_errors, cycle_projection_errors


class DailyPackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Synthetic test")
        self.git("config", "user.email", "test@example.invalid")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def write(self, path, body):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")
        return {"path": path, "git_blob_sha": git_blob(p.read_bytes())}

    def test_current_and_historical_identity(self):
        original = self.write("record.json", '{"value":1}\n')
        self.git("add", ".")
        self.git("commit", "-qm", "original")
        pinned = dict(original, commit=self.git("rev-parse", "HEAD"))
        current = self.write("record.json", '{"value":2}\n')
        self.assertEqual(verify_source_ref(self.root, current)[0], "VERIFIED_CURRENT")
        self.assertEqual(verify_source_ref(self.root, pinned)[0], "VERIFIED_PINNED")
        self.assertEqual(verify_source_ref(self.root, original)[0], "ERROR")

    def test_missing_commit_distinct_from_mismatch(self):
        ref = self.write("record.json", "{}\n")
        self.assertEqual(verify_source_ref(self.root, dict(ref, commit="a"*40))[0], "UNAVAILABLE_PIN")
        self.assertEqual(verify_source_ref(self.root, dict(ref, commit="invalid"))[0], "ERROR")

    def test_missing_and_noncanonical_path(self):
        ref = {"path": "missing.json", "git_blob_sha": "a"*40}
        self.assertEqual(verify_source_ref(self.root, ref)[0], "ERROR")
        self.assertEqual(verify_source_ref(self.root, dict(ref, path="../outside"))[0], "ERROR")

    def presentation(self):
        return {"format_version": "1.0", "source_commit": "a"*40,
                "original_presentation": [], "aligned_at_utc": None,
                "acquisition": {"new_acquisition_by_alignment": False,
                                "original_review_count": 0, "window_note": "Gate only"}}

    def test_fresh_gate_only_presentation(self):
        self.assertEqual(presentation_errors(self.presentation()), [])

    def test_reconciliation_requires_pin_and_clock(self):
        d = self.presentation()
        d["original_presentation"] = [{"path": "README.md"}]
        self.assertEqual(len(presentation_errors(d)), 2)
        d["original_presentation"][0]["commit"] = "b"*40
        d["aligned_at_utc"] = "2026-12-01T00:00:00Z"
        self.assertEqual(presentation_errors(d), [])

    def test_fresh_presentation_rejects_fake_alignment_clock(self):
        d = self.presentation()
        d["aligned_at_utc"] = "2026-12-01T00:00:00Z"
        self.assertTrue(presentation_errors(d))

    def test_cycle_projection_and_inventory(self):
        day = "2026-12-02"
        cid = "cycle-" + day + "-pst-01"
        folder = "studies/osf-vshwk/cycles/" + cid
        # Synthetic future incomplete cycle; no assumption of 22 attempts here.
        source = {"cycle_id": cid, "logical_day": {"date": day},
                  "expected_endpoints": 22, "primary_endpoint_attempts": 21,
                  "not_queried_endpoints": 1,
                  "primary_retrieval_statuses": {"RESPONSE_PARTIAL": 21, "NOT_QUERIED": 1},
                  "relationship_verification_statuses": {"UNRESOLVED": 21, "NOT_ASSESSED": 1},
                  "capture_window_utc": [], "per_layer_classification": [],
                  "nested_lineage_layer_classification": [], "study_units": {},
                  "disposition": "SYNTHETIC"}
        ref = self.write(folder + "/cycle-summary.json", json.dumps(source))
        receipt = self.write(folder + "/evidence/receipt.json", "{}")
        inventory = {ref["path"], receipt["path"]}
        projection = dict(source, summary=ref)
        self.assertEqual(cycle_projection_errors(self.root, projection, day, inventory), [])
        self.assertTrue(cycle_projection_errors(self.root, dict(projection, primary_endpoint_attempts=22), day, inventory))
        self.assertTrue(cycle_projection_errors(self.root, projection, day, {ref["path"]}))


if __name__ == "__main__":
    unittest.main()
