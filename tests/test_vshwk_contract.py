from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.check_vshwk_contract import ContractError, validate, validate_attempt_clock


class VshwkContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "studies" / "osf-vshwk",
                        self.root / "studies" / "osf-vshwk")

    def tearDown(self):
        self.tmp.cleanup()


    def test_unretained_attempt_clock_is_explicit_and_non_inferred(self):
        declared = datetime.fromisoformat("2026-12-12T09:08:31.663+00:00")
        row = {
            "primary_attempt_clock_state": "NOT_RETAINED",
            "primary_attempt_clock_unavailable_reason": "Per-endpoint clocks were not retained.",
        }
        self.assertEqual(
            validate_attempt_clock(row, "ENDPOINT_ERROR", declared,
                                    "2026-12-12", "America/Los_Angeles", "L1-A-head"),
            (None, None),
        )

    def test_unretained_attempt_clock_requires_reason(self):
        declared = datetime.fromisoformat("2026-12-12T09:08:31.663+00:00")
        with self.assertRaisesRegex(ContractError, "requires a reason"):
            validate_attempt_clock({"primary_attempt_clock_state": "NOT_RETAINED"},
                                   "ENDPOINT_ERROR", declared,
                                   "2026-12-12", "America/Los_Angeles", "L1-A-head")

    def test_unretained_attempt_clock_rejects_inferred_timestamp(self):
        declared = datetime.fromisoformat("2026-12-12T09:08:31.663+00:00")
        row = {
            "primary_attempt_clock_state": "NOT_RETAINED",
            "primary_attempt_clock_unavailable_reason": "Per-endpoint clocks were not retained.",
            "primary_attempt_start_utc": "2026-12-12T09:14:09.427Z",
        }
        with self.assertRaisesRegex(ContractError, "cannot carry inferred timestamps"):
            validate_attempt_clock(row, "ENDPOINT_ERROR", declared,
                                   "2026-12-12", "America/Los_Angeles", "L1-A-head")

    def test_current_study_package_passes(self):
        result = validate(self.root)
        self.assertEqual(result["manifest_endpoints"], 22)
        validated_ids = {item["cycle_id"] for item in result["cycles_validated"]}
        self.assertEqual(len(validated_ids), len(result["cycles_validated"]))
        self.assertTrue({
            "cycle-2026-11-23-pst-01", "cycle-2026-11-25-pst-01",
            "cycle-2026-11-26-pst-02",
        }.issubset(validated_ids))
        cycle_root = self.root / "studies" / "osf-vshwk" / "cycles"
        discovered_ids = {p.name for p in cycle_root.glob("cycle-*") if p.is_dir()}
        self.assertEqual(validated_ids, discovered_ids - {"cycle-2026-11-24-pst-01"})
        self.assertTrue(all(item["endpoint_rows"] == 22 for item in result["cycles_validated"]))
        self.assertEqual(len(result["incomplete_custody"]), 1)
        self.assertEqual(result["incomplete_custody"][0]["cycle_id"], "cycle-2026-11-24-pst-01")
        self.assertIsNone(result["incomplete_custody"][0]["endpoint_rows"])
        self.assertFalse(result["incomplete_custody"][0]["counted_as_validated_cycle"])

    def test_unclassified_orphan_is_rejected(self):
        path = self.root / "studies/osf-vshwk/cycles/cycle-2026-11-24-pst-01/custody-gap.json"
        path.unlink()
        with self.assertRaisesRegex(ContractError, "missing required artifact"):
            validate(self.root)

    def test_partial_recovery_is_not_exempted(self):
        path = self.root / "studies/osf-vshwk/cycles/cycle-2026-11-24-pst-01/precollection-intent.json"
        path.write_text("{}\n", encoding="utf-8")
        with self.assertRaisesRegex(ContractError, "partial recovery"):
            validate(self.root)

    def test_historical_custody_index_mutation_is_rejected(self):
        path = self.root / "studies/osf-vshwk/cycles/cycle-2026-11-24-pst-01/evidence/README.md"
        with path.open("a", encoding="utf-8") as handle:
            handle.write("\n")
        with self.assertRaisesRegex(ContractError, "custody index Git blob mismatch"):
            validate(self.root)

    def test_duplicate_endpoint_row_is_rejected(self):
        path = (self.root / "studies/osf-vshwk/cycles/"
                "cycle-2026-11-23-pst-01/endpoint-outcome-index.jsonl")
        first_row = path.read_text(encoding="utf-8").splitlines()[0]
        with path.open("a", encoding="utf-8") as handle:
            handle.write(first_row + "\n")
        with self.assertRaisesRegex(ContractError, "duplicate endpoint IDs"):
            validate(self.root)

    def test_raw_source_ledger_mutation_is_rejected(self):
        path = (self.root / "studies/osf-vshwk/cycles/"
                "cycle-2026-11-23-pst-01/evidence/github-attempts.jsonl")
        with path.open("a", encoding="utf-8") as handle:
            handle.write("\n")
        with self.assertRaisesRegex(ContractError, "Git blob"):
            validate(self.root)

    def test_public_description_drift_is_rejected(self):
        path = self.root / "studies/osf-vshwk/public-project-description.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nExtra sentence.\n",
                        encoding="utf-8")
        with self.assertRaisesRegex(ContractError, "Description mirror differs"):
            validate(self.root)

    def test_summary_denominator_drift_is_rejected(self):
        path = (self.root / "studies/osf-vshwk/cycles/"
                "cycle-2026-11-23-pst-01/cycle-summary.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        data["primary_endpoint_attempts"] = 21
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ContractError, "primary attempt count mismatch"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
