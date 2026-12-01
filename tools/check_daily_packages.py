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

def main():
    errors, shallow_pins, files, packages = [], set(), set(), []
    checked_refs = 0
    def require(ok, message):
        if not ok:
            errors.append(message)

    def ref_check(ref, context):
        nonlocal checked_refs
        checked_refs += 1
        if not isinstance(ref, dict):
            errors.append(f"{context}: invalid source ref")
            return
        p, sha, commit = ref.get("path"), ref.get("git_blob_sha"), ref.get("commit")
        if not isinstance(p, str) or not p or not isinstance(sha, str) or not HEX.fullmatch(sha):
            errors.append(f"{context}: missing path or blob identity")
            return
        loc = ROOT / p
        if loc.resolve() != ROOT and ROOT not in loc.resolve().parents:
            errors.append(f"{context}: path escapes repository")
            return
        if commit:
            if not isinstance(commit, str) or not HEX.fullmatch(commit):
                errors.append(f"{context}: invalid pinned commit")
                return
            available = subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=ROOT, capture_output=True)
            if available.returncode:
                shallow_pins.add(commit)
                return
            got = subprocess.run(["git", "rev-parse", f"{commit}:{p}"], cwd=ROOT, capture_output=True, text=True)
            require(got.returncode == 0 and got.stdout.strip() == sha, f"{context}: pinned source mismatch {p}")
        else:
            require(loc.is_file(), f"{context}: source missing {p}")
            if loc.is_file():
                require(git_blob(loc.read_bytes()) == sha, f"{context}: source blob mismatch {p}")
                files.add(p)

    for study, (sid, project) in STUDIES.items():
        study_root = ROOT / "studies" / study
        days = {int(p.name[3:]): p for p in study_root.iterdir() if p.is_dir() and re.fullmatch(r"day[1-9][0-9]*", p.name)}
        require(set(range(1, 9)) <= set(days), f"{study}: missing reconciled Day 1–8")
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
                require(report.startswith(f"# Day {n} ") and expected in report.splitlines()[0], f"{context}: report title mismatch")
                require(all(len(re.findall(r"^## "+re.escape(h)+r"$", report, re.M)) == 1 for h in HEADINGS), f"{context}: report sections missing/duplicated")
                require(evidence.startswith(f"# Day {n} ") and "## Retained records\n" in evidence and "## Scope and limitations\n" in evidence, f"{context}: evidence index format")
                require("(summary.json)" in report and "(evidence/README.md)" in report, f"{context}: report entrypoint links")
                for k in ("status", "work_scope", "results", "limitations"):
                    require(isinstance(d[k], str) and bool(d[k].strip()), f"{context}: blank {k}")
                require(bool(d["comparison"]["interpretation"].strip()), f"{context}: blank comparison")
                require(d["acquisition"]["new_acquisition_by_alignment"] is False, f"{context}: alignment falsely claims new acquisition")
                for k in ("source_records", "source_inventory"):
                    require(isinstance(d[k], list) and bool(d[k]), f"{context}: empty {k}")
                inventory = {r["path"] for r in d["source_inventory"]}
                expected_local = {(day / p).relative_to(ROOT).as_posix() for p in local-ENTRYPOINTS}
                require(expected_local <= inventory, f"{context}: local files omitted from inventory {sorted(expected_local-inventory)}")
                require(len(inventory) == len(d["source_inventory"]), f"{context}: duplicate inventory path")
                for p in inventory:
                    relative = Path(os.path.relpath(ROOT / p, day / "evidence")).as_posix()
                    require(f"]({relative})" in evidence, f"{context}: evidence link missing {p}")
                for ref in d["source_records"] + d["source_inventory"] + d["comparison"]["source_records"] + d["original_presentation"]:
                    ref_check(ref, context)
                if study == "osf-wa5v8":
                    require(summary.get("prospective_cells_added") == 0 if n <= 8 else True, f"{context}: historical prospective-cell drift")
                elif n == 1:
                    require(summary.get("primary_endpoint_attempts") is None and summary.get("actual_acquisition_window_utc") is None and not summary["independent_cycles"], f"{context}: custody gap promoted")
                else:
                    for cycle in summary["independent_cycles"]:
                        require(cycle["primary_endpoint_attempts"] == 22 and sum(cycle["primary_retrieval_statuses"].values()) == 22 and sum(cycle["relationship_verification_statuses"].values()) == 22, f"{context}: cycle count mismatch")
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
    print(json.dumps({"packages": packages, "files_read": len(files), "source_references_checked_or_reported": checked_refs,
                      "historical_pins_unavailable_in_shallow_checkout": sorted(shallow_pins),
                      "errors": errors, "scientific_validity_verified": False}, indent=2))
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
