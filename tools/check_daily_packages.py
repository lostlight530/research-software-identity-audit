#!/usr/bin/env python3
"""Advisory audit of daily presentation/custody, not scientific eligibility."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
STUDIES = {"osf-wa5v8": ("OSF_5B329", "wa5v8"), "osf-vshwk": ("OSF_VSHWK", "AUHJF")}
HEADINGS = ("Research status and scope", "Results and comparison", "Evidence and provenance", "Limitations and disposition")
PACKAGE_KEYS = {"format_version", "status", "work_scope", "results", "comparison", "limitations", "acquisition", "source_records", "source_inventory", "original_presentation", "aligned_at_utc", "source_commit"}
ENTRYPOINTS = {"README.md", "summary.json", "evidence/README.md"}
HEX = re.compile(r"^[0-9a-f]{40}$")
NAME = re.compile(r"^(README(?:\.source)?\.md|[a-z0-9][a-z0-9._-]*)$")

def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def verify_source_ref(root, ref):
    """Return (status, detail); distinguish unavailable history from mismatch."""
    if not isinstance(ref, dict):
        return "ERROR", "invalid source ref"
    p, sha, commit = ref.get("path"), ref.get("git_blob_sha"), ref.get("commit")
    if not isinstance(p, str) or not p or not isinstance(sha, str) or not HEX.fullmatch(sha):
        return "ERROR", "missing path or blob identity"
    if "\\" in p or Path(p).is_absolute() or any(part in ("", ".", "..") for part in p.split("/")):
        return "ERROR", "noncanonical repository-relative path"
    loc = root / p
    if root.resolve() not in loc.resolve().parents:
        return "ERROR", "path escapes repository"
    if commit is not None:
        if not isinstance(commit, str) or not HEX.fullmatch(commit):
            return "ERROR", "invalid pinned commit"
        available = subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=root, capture_output=True)
        if available.returncode:
            return "UNAVAILABLE_PIN", commit
        got = subprocess.run(["git", "rev-parse", f"{commit}:{p}"], cwd=root, capture_output=True, text=True)
        if got.returncode or got.stdout.strip() != sha:
            return "ERROR", f"pinned source mismatch {p}"
        return "VERIFIED_PINNED", p
    if not loc.is_file():
        return "ERROR", f"source missing {p}"
    if git_blob(loc.read_bytes()) != sha:
        return "ERROR", f"source blob mismatch {p}"
    return "VERIFIED_CURRENT", p


def structured_source_refs(value):
    """Enumerate explicit repository path/blob references, including nested projections."""
    if isinstance(value, dict):
        if "path" in value and "git_blob_sha" in value:
            yield value
        for child in value.values():
            yield from structured_source_refs(child)
    elif isinstance(value, list):
        for child in value:
            yield from structured_source_refs(child)


def presentation_errors(d):
    """Fresh closure and later reconciliation share a format, not a clock."""
    errors = []
    if d.get("format_version") != "1.0":
        errors.append("unknown daily presentation format")
    if not isinstance(d.get("source_commit"), str) or not HEX.fullmatch(d["source_commit"]):
        errors.append("invalid source_commit")
    if not isinstance(d.get("original_presentation"), list):
        errors.append("original_presentation must be a list")
    elif d["original_presentation"]:
        if not isinstance(d.get("aligned_at_utc"), str) or not d["aligned_at_utc"].strip():
            errors.append("reconciliation requires actual alignment clock")
        if any(not isinstance(r, dict) or not r.get("commit") for r in d["original_presentation"]):
            errors.append("superseded presentation requires pinned references")
    elif d.get("aligned_at_utc") is not None:
        errors.append("fresh presentation has no alignment clock; use null")
    if d["acquisition"].get("new_acquisition_by_alignment") is not False:
        errors.append("presentation falsely claims new acquisition by alignment")
    count = d["acquisition"].get("original_review_count")
    if type(count) is not int or count < 0:
        errors.append("invalid original_review_count")
    if not isinstance(d["acquisition"].get("window_note"), str) or not d["acquisition"]["window_note"].strip():
        errors.append("missing window explanation")
    return errors


def nested_reference_errors(manifest, bundles):
    """Advisory v1 derived-reference check, not new scientific eligibility."""
    expected = {}
    for endpoint in manifest["endpoint_manifest"]:
        scope = endpoint["scope"]
        lineages = ("A", "B") if scope in ("shared", "shared_candidate") else (scope,)
        for lineage in lineages:
            expected.setdefault((lineage, endpoint["layer"]), set()).add(endpoint["endpoint_id"])
    errors, seen = [], set()
    for bundle in bundles:
        key = (bundle.get("lineage"), bundle.get("layer"))
        ids = bundle.get("endpoint_ids")
        if key not in expected or key in seen:
            errors.append(f"unexpected or duplicate nested bundle {key}")
        elif not isinstance(ids, list) or len(ids) != len(set(ids)) or set(ids) != expected[key]:
            errors.append(f"nested endpoint reference mismatch {key}")
        seen.add(key)
    if seen != set(expected):
        errors.append("missing or unexpected nested bundle keys")
    return errors


def cycle_projection_errors(root, cycle, reporting_day, inventory):
    """Check daily projection against its canonical cycle, without new scientific rules."""
    cid = cycle.get("cycle_id")
    if not isinstance(cid, str) or not re.fullmatch(r"cycle-" + re.escape(reporting_day) + r"-pst-\d{2,}", cid):
        return ["cycle identity/date mismatch"]
    folder = f"studies/osf-vshwk/cycles/{cid}"
    source = cycle.get("summary")
    if not isinstance(source, dict) or source.get("path") != folder + "/cycle-summary.json":
        return [f"{cid}: wrong canonical summary reference"]
    status, detail = verify_source_ref(root, source)
    if status != "VERIFIED_CURRENT":
        return [f"{cid}: canonical summary not verified: {detail}"]
    actual = json.loads((root / source["path"]).read_text(encoding="utf-8"))
    errors = []
    if actual.get("cycle_id") != cid or actual.get("logical_day", {}).get("date") != reporting_day:
        errors.append(f"{cid}: canonical identity/date mismatch")
    # The original Day 0 cycle predates the later summary envelope. Read its
    # original fields without rewriting the canonical record or reclassifying it.
    if cid == "cycle-2026-11-23-pst-01":
        actual = dict(actual, not_queried_endpoints=len(actual["unattempted_endpoint_ids"]),
                      nested_lineage_layer_classification=actual["nested_lineage_level_bundles"],
                      disposition=actual["conclusion"])
    for key in ("expected_endpoints", "primary_endpoint_attempts", "not_queried_endpoints",
                "primary_retrieval_statuses", "relationship_verification_statuses",
                "capture_window_utc", "per_layer_classification",
                "nested_lineage_layer_classification", "study_units", "disposition"):
        if key not in cycle or key not in actual or cycle[key] != actual[key]:
            errors.append(f"{cid}: canonical projection mismatch {key}")
    if actual.get("manifest_version") == 1:
        manifest = json.loads((root / "studies/osf-vshwk/contract/endpoints-v1.json").read_text(encoding="utf-8"))
        errors.extend(f"{cid}: {msg}" for msg in nested_reference_errors(manifest, actual["nested_lineage_layer_classification"]))
    expected_files = {p.relative_to(root).as_posix() for p in (root / folder).rglob("*") if p.is_file()}
    if not expected_files <= inventory:
        errors.append(f"{cid}: missing canonical inventory paths {sorted(expected_files-inventory)}")
    return errors


def main():
    errors, shallow_pins, files, packages = [], set(), set(), []
    ref_counts = {"VERIFIED_CURRENT": 0, "VERIFIED_PINNED": 0, "UNAVAILABLE_PIN": 0, "ERROR": 0}
    def require(ok, message):
        if not ok:
            errors.append(message)

    def ref_check(ref, context):
        status, detail = verify_source_ref(ROOT, ref)
        ref_counts[status] += 1
        if status == "UNAVAILABLE_PIN":
            shallow_pins.add(detail)
        elif status == "ERROR":
            errors.append(f"{context}: {detail}")
        elif status == "VERIFIED_CURRENT":
            files.add(detail)

    for study, (sid, project) in STUDIES.items():
        study_root = ROOT / "studies" / study
        days = {int(p.name[3:]): p for p in study_root.iterdir() if p.is_dir() and re.fullmatch(r"day(?:0|[1-9][0-9]*)", p.name)}
        require(set(range(12)) <= set(days), f"{study}: missing reconciled Day 0–11")
        for n, day in sorted(days.items()):
            context = f"{study}/day{n}"
            local = {p.relative_to(day).as_posix() for p in day.rglob("*") if p.is_file()}
            files.update((day / p).relative_to(ROOT).as_posix() for p in local)
            require(ENTRYPOINTS <= local, f"{context}: missing entrypoints {sorted(ENTRYPOINTS-local)}")
            if not ENTRYPOINTS <= local:
                continue
            try:
                report = (day / "README.md").read_text(encoding="utf-8")
                evidence = (day / "evidence/README.md").read_text(encoding="utf-8")
                summary = json.loads((day / "summary.json").read_text(encoding="utf-8"))
                d = summary["daily_package"]
                require(isinstance(d, dict) and PACKAGE_KEYS <= set(d), f"{context}: incomplete daily_package")
                require(summary["study"] == sid and summary["project"] == project and summary["task_day"] == f"DAY_{n}", f"{context}: study/day identity mismatch")
                expected = (date(2026, 11, 23) + timedelta(days=n)).isoformat()
                require(summary["reporting_day"] == expected and summary["reporting_timezone"] == "America/Los_Angeles", f"{context}: reporting date mismatch")
                # Presentation only: a shared study start does not confer prospective eligibility.
                start = summary.get("observation_program_start", {})
                require(start == {
                    "task_day": "DAY_0",
                    "reporting_day": "2026-11-23",
                    "reporting_timezone": "America/Los_Angeles",
                    "first_observation_class": "diagnostic_observation" if study == "osf-wa5v8" else "formal_prospective_cycle",
                    "prospective_path_role": "intended_best_case_not_prerequisite_for_formal_research_observation",
                }, f"{context}: formal Day 0 observation start presentation mismatch")
                require("Formal research observation start: Pacific Day 0 (2026-11-23)" in report, f"{context}: missing formal Day 0 observation start label")
                require(report.startswith(f"# Day {n} ") and expected in report.splitlines()[0], f"{context}: report title mismatch")
                require(all(len(re.findall(r"^## "+re.escape(h)+r"$", report, re.M)) == 1 for h in HEADINGS), f"{context}: report sections missing/duplicated")
                require(evidence.startswith(f"# Day {n} ") and "## Retained records\n" in evidence and "## Scope and limitations\n" in evidence, f"{context}: evidence index format")
                require("(summary.json)" in report and "(evidence/README.md)" in report, f"{context}: report entrypoint links")
                for k in ("status", "work_scope", "results", "limitations"):
                    require(isinstance(d[k], str) and bool(d[k].strip()), f"{context}: blank {k}")
                require(bool(d["comparison"]["interpretation"].strip()), f"{context}: blank comparison")
                errors.extend(f"{context}: {msg}" for msg in presentation_errors(d))
                for k in ("source_records", "source_inventory"):
                    require(isinstance(d[k], list) and bool(d[k]), f"{context}: empty {k}")
                inventory = {r["path"] for r in d["source_inventory"]}
                expected_local = {(day / p).relative_to(ROOT).as_posix() for p in local-ENTRYPOINTS}
                require(expected_local <= inventory, f"{context}: local files omitted from inventory {sorted(expected_local-inventory)}")
                require(len(inventory) == len(d["source_inventory"]), f"{context}: duplicate inventory path")
                for p in inventory:
                    relative = Path(os.path.relpath(ROOT / p, day / "evidence")).as_posix()
                    require(f"]({relative})" in evidence, f"{context}: evidence link missing {p}")
                # Keep explicit envelope validation even when a malformed row
                # lacks one of the two keys required by recursive discovery.
                for ref in d["source_records"] + d["source_inventory"] + d["comparison"]["source_records"] + d["original_presentation"]:
                    if not isinstance(ref, dict) or not {"path", "git_blob_sha"} <= set(ref):
                        ref_check(ref, context)
                for ref in structured_source_refs(summary):
                    ref_check(ref, context)
                if study == "osf-wa5v8":
                    require(summary.get("prospective_cells_added") == 0 if n <= 8 else True, f"{context}: historical prospective-cell drift")
                elif n == 1:
                    require(summary.get("primary_endpoint_attempts") is None and summary.get("actual_acquisition_window_utc") is None and not summary["independent_cycles"], f"{context}: custody gap promoted")
                if study == "osf-vshwk":
                    cycles = summary["independent_cycles"]
                    require(len(cycles) == d["acquisition"]["original_review_count"], f"{context}: review count mismatch")
                    canonical = {p.parent.name for p in (study_root / "cycles").glob(f"cycle-{expected}-pst-*/cycle-summary.json")}
                    ids = [c["cycle_id"] for c in cycles]
                    require(len(ids) == len(set(ids)) and set(ids) == canonical, f"{context}: missing or duplicate canonical cycles")
                    for cycle in cycles:
                        errors.extend(f"{context}: {msg}" for msg in cycle_projection_errors(ROOT, cycle, expected, inventory))
                        if n <= 8:
                            require(cycle["primary_endpoint_attempts"] == 22 and sum(cycle["primary_retrieval_statuses"].values()) == 22 and sum(cycle["relationship_verification_statuses"].values()) == 22, f"{context}: historical cycle count mismatch")
                packages.append({"study": study, "day": n, "status": d["status"], "local_files": len(local), "inventory_files": len(inventory)})
            except (OSError, UnicodeError, ValueError, KeyError, TypeError, AttributeError) as exc:
                errors.append(f"{context}: {exc}")

    for p in sorted(files):
        loc = ROOT / p
        try:
            raw = loc.read_bytes()
            require(bool(raw.strip()), f"{p}: empty/whitespace-only file")
            require(all(NAME.fullmatch(part) for part in Path(p).parts), f"{p}: filename convention")
            if loc.suffix in (".json", ".jsonl", ".md"):
                text = raw.decode("utf-8")
                if loc.suffix == ".json":
                    json.loads(text)
                elif loc.suffix == ".jsonl":
                    for line in text.splitlines():
                        if line.strip():
                            json.loads(line)
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{p}: {exc}")
    print(json.dumps({"packages": packages, "files_read": len(files), "source_references_checked_or_reported": sum(ref_counts.values()),
                      "source_reference_status_counts": ref_counts,
                      "custody_validation_status": "FAILED" if errors else "PARTIAL_UNAVAILABLE_PIN" if shallow_pins else "PASS",
                      "historical_pins_unavailable_in_shallow_checkout": sorted(shallow_pins),
                      "errors": errors, "scientific_validity_verified": False}, indent=2))
    return int(bool(errors or shallow_pins))

if __name__ == "__main__":
    raise SystemExit(main())
