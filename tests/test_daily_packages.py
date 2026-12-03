"""Synthetic offline regression tests; no provider or research acquisitions."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.check_daily_packages import git_blob, verify_source_ref, presentation_errors, cycle_projection_errors, structured_source_refs, nested_reference_errors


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

    def test_recursive_reference_discovery(self):
        a = {"path": "first.json", "git_blob_sha": "a"*40}
        b = {"path": "nested.json", "git_blob_sha": "b"*40, "commit": "c"*40}
        summary = {"daily_package": {"source_records": [a]},
                   "projection": [{"source": b}, {"repeated": a}, {"path": "not-a-blob-ref"}]}
        self.assertEqual(list(structured_source_refs(summary)), [a, b, a])

    def test_shared_candidate_reference_is_required_for_both_lineages(self):
        manifest = {"endpoint_manifest": [
            {"endpoint_id": "a", "layer": "L1", "scope": "A"},
            {"endpoint_id": "b", "layer": "L1", "scope": "B"},
            {"endpoint_id": "project", "layer": "L2", "scope": "shared"},
            {"endpoint_id": "orcid", "layer": "L7", "scope": "shared_candidate"},
        ]}
        bundles = [{"lineage": l, "layer": layer, "endpoint_ids": ids}
                   for l, local in (("A", "a"), ("B", "b"))
                   for layer, ids in (("L1", [local]), ("L2", ["project"]), ("L7", ["orcid"]))]
        self.assertEqual(nested_reference_errors(manifest, bundles), [])
        bundles[-1]["endpoint_ids"] = []
        self.assertTrue(nested_reference_errors(manifest, bundles))
        bundles[-1]["endpoint_ids"] = ["orcid", "orcid"]
        self.assertTrue(nested_reference_errors(manifest, bundles))
        bundles[-1]["endpoint_ids"] = ["orcid"]
        self.assertTrue(nested_reference_errors(manifest, bundles[:-1]))
        self.assertTrue(nested_reference_errors(manifest, bundles + [bundles[0]]))

    def test_day0_legacy_projection_preserves_source_fields(self):
        day = "2026-11-23"
        cid = "cycle-" + day + "-pst-01"
        folder = "studies/osf-vshwk/cycles/" + cid
        source = {"cycle_id": cid, "logical_day": {"date": day},
                  "expected_endpoints": 22, "primary_endpoint_attempts": 22,
                  "unattempted_endpoint_ids": [],
                  "primary_retrieval_statuses": {"RESPONSE_COMPLETE": 4, "RESPONSE_PARTIAL": 9, "ENDPOINT_ERROR": 9},
                  "relationship_verification_statuses": {"VERIFIED_DIRECT_LINK": 8, "RECORD_FOUND_LINK_UNVERIFIED": 3, "NOT_ASSESSED": 11},
                  "capture_window_utc": ["a", "b"], "per_layer_classification": [],
                  "nested_lineage_level_bundles": [{"lineage": "A", "state": "ATTEMPTED_PARTIAL"}],
                  "study_units": {}, "conclusion": "CYCLE_ATTEMPTS_CLOSED_WITH_UNRESOLVED_RESULTS"}
        ref = self.write(folder + "/cycle-summary.json", json.dumps(source))
        projection = dict(source, summary=ref, not_queried_endpoints=0,
                          nested_lineage_layer_classification=source["nested_lineage_level_bundles"],
                          disposition=source["conclusion"])
        self.assertEqual(cycle_projection_errors(self.root, projection, day, {ref["path"]}), [])
        self.assertTrue(cycle_projection_errors(self.root, dict(projection, nested_lineage_layer_classification=[]), day, {ref["path"]}))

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
