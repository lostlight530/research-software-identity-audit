#!/usr/bin/env python3
"""Read-only, dependency-free syntax and local-link audit of tracked text files."""
from __future__ import annotations

import argparse
import csv
import io
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {
    ".md", ".markdown", ".rst", ".txt", ".json", ".jsonl", ".csv",
    ".yaml", ".yml", ".toml", ".ini", ".cfg", ".py", ".sh", ".xml", ".svg",
}
TEXT_FILENAMES = {".gitignore", ".gitattributes"}
INLINE_LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
REFERENCE_LINK = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)")
HTML_HREF = re.compile(r"\bhref\s*=\s*([\x22'])(.*?)\1", re.IGNORECASE)
FENCE = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")
INLINE_CODE = re.compile(r"(\x60+).*?\1")


def tracked_paths(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=root, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return sorted(p.decode("utf-8") for p in result.stdout.split(b"\0") if p)


def markdown_lines_without_code(text: str):
    fence_char: str | None = None
    for number, raw in enumerate(text.splitlines(), start=1):
        match = FENCE.match(raw)
        if match:
            char = match.group(1)[0]
            if fence_char is None:
                fence_char = char
            elif fence_char == char:
                fence_char = None
            continue
        if fence_char is not None:
            continue
        yield number, INLINE_CODE.sub("", raw)


def markdown_targets(text: str):
    """Yield (line, target) for inline, reference-definition and HTML href links."""
    for number, line in markdown_lines_without_code(text):
        for pattern in (INLINE_LINK, REFERENCE_LINK, HTML_HREF):
            for match in pattern.finditer(line):
                target = match.group(1) if pattern is not HTML_HREF else match.group(2)
                target = target.strip()
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                yield number, target


def local_target_exists(root: Path, source: Path, target: str) -> bool:
    if not target or target.startswith("//"):
        return True
    try:
        parsed = urlsplit(target)
    except ValueError:
        return False
    if parsed.scheme or parsed.netloc:
        return True
    path_text = unquote(parsed.path)
    if not path_text:
        return True  # fragment-only link

    # A moved historical Markdown file keeps its original relative-link base.
    # Resolve against that source location first, then map the target through
    # the append-only path ledger. Never rewrite the historical source bytes.
    source_relative = source.as_posix()
    source_aliases = (
        ("history/documentation/scholarly-reviews/", "scholarly/"),
        ("history/documentation/record-path-conventions.source.md", "monitoring/NAMING.md"),
        ("history/diagnostics/", "monitoring/"),
        ("history/evidence/", "evidence/"),
        ("history/documentation/", "docs/history/"),
        ("history/repository-inventory/", "docs/repository-inventory/"),
    )
    source_candidates = [source]
    for current_prefix, original_prefix in source_aliases:
        if source_relative.startswith(current_prefix):
            source_candidates.append(Path(original_prefix + source_relative[len(current_prefix):]))
            break

    target_aliases = (
        ("scholarly/closeout-review-2026-10-10.md", "history/documentation/scholarly-reviews/closeout-review-2026-10-10.md"),
        ("scholarly/control-repository-review-2026-10-12.md", "history/documentation/scholarly-reviews/control-repository-review-2026-10-12.md"),
        ("scholarly/fixed-ten-release-identity-review-2026-10-10.md", "history/documentation/scholarly-reviews/fixed-ten-release-identity-review-2026-10-10.md"),
        ("scholarly/identity-footprint-delta-2026-10-10.md", "history/documentation/scholarly-reviews/identity-footprint-delta-2026-10-10.md"),
        ("scholarly/identity-footprint-new-dois-2026-10-10.csv", "history/documentation/scholarly-reviews/identity-footprint-new-dois-2026-10-10.csv"),
        ("scholarly/infrastructure-review-2026-10-10.md", "history/documentation/scholarly-reviews/infrastructure-review-2026-10-10.md"),
        ("scholarly/maintainer-interface-crosswalk-2026-11-15.md", "history/documentation/scholarly-reviews/maintainer-interface-crosswalk-2026-11-15.md"),
        ("scholarly/release-identity-reconciliation-2026-10-18.md", "history/documentation/scholarly-reviews/release-identity-reconciliation-2026-10-18.md"),
        ("scholarly/release-readiness-2026-10-18.md", "history/documentation/scholarly-reviews/release-readiness-2026-10-18.md"),
        ("provenance/candidate-path-map-2026-10-15.csv", "history/migrations/candidate-path-map-2026-10-15.csv"),
        ("monitoring/NAMING.md", "history/documentation/record-path-conventions.source.md"),
        ("monitoring/path-migration-2026-10-08.csv", "history/migrations/monitoring-path-migration-2026-10-08.csv"),
        ("monitoring/", "history/diagnostics/"),
        ("evidence/", "history/evidence/"),
        ("docs/history/legacy-monitoring-evidence-file-roles-2026-11-25.csv", "history/catalogs/legacy-monitoring-evidence-file-roles-2026-11-25.csv"),
        ("docs/history/path-migration-2026-11-25.csv", "history/migrations/path-migration-2026-11-25.csv"),
        ("docs/history/", "history/documentation/"),
        ("docs/repository-inventory/", "history/repository-inventory/"),
    )
    for source_base in source_candidates:
        candidate = ((root / path_text.lstrip("/")) if path_text.startswith("/")
                     else (root / source_base.parent / path_text))
        try:
            candidate = candidate.resolve()
            candidate.relative_to(root.resolve())
        except (OSError, ValueError):
            continue
        if candidate.exists():
            return True
        relative = candidate.relative_to(root.resolve()).as_posix()
        # The blocked Day 3 attempt's original report is byte-preserved evidence.
        # Resolve its one historical gate locator only when BOTH exact blobs survive.
        if (source_relative == "studies/osf-vshwk/capture-gaps/2026-11-26-pst-01/original-report.md"
                and relative == "studies/startup-gate-review-2026-11-26.json"):
            original = root / source_relative
            relocated = root / "studies/governance/startup-gate-review-2026-11-26.json"
            def blob_id(path):
                raw = path.read_bytes()
                return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
            if (original.is_file() and relocated.is_file()
                    and blob_id(original) == "c8db689eb3dceade411f2f4ae305580e5f0747e5"
                    and blob_id(relocated) == "dae4d3395ec63e63b8b7e7cdb2e29fc44c3a03b4"):
                return True
        for old_prefix, new_prefix in target_aliases:
            if relative == old_prefix.rstrip("/") or relative.startswith(old_prefix):
                destination = root / (new_prefix + relative[len(old_prefix):])
                if destination.exists():
                    return True
    return False


def audit(root: Path, paths: list[str]) -> dict:
    errors: list[dict] = []
    text_files = markdown_files = json_files = csv_files = svg_files = binary_files = 0
    links_checked = 0

    for relative in paths:
        path = root / relative
        if not path.is_file():
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in TEXT_FILENAMES:
            binary_files += 1
            continue
        text_files += 1
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append({"kind": "invalid_utf8", "path": relative, "detail": str(exc)})
            continue
        except OSError as exc:
            errors.append({"kind": "read_error", "path": relative, "detail": str(exc)})
            continue

        if path.suffix.lower() == ".svg":
            svg_files += 1
            try:
                svg = ElementTree.fromstring(content)
            except ElementTree.ParseError as exc:
                errors.append({"kind": "invalid_svg_xml", "path": relative, "detail": str(exc)})
            else:
                if svg.tag != "{http://www.w3.org/2000/svg}svg":
                    errors.append({"kind": "invalid_svg_root", "path": relative, "detail": "Expected an SVG namespace root"})

        if path.suffix.lower() == ".json":
            json_files += 1
            try:
                json.loads(content)
            except json.JSONDecodeError as exc:
                errors.append({"kind": "invalid_json", "path": relative, "line": exc.lineno, "column": exc.colno, "detail": exc.msg})

        if path.suffix.lower() == ".csv":
            csv_files += 1
            try:
                rows = list(csv.reader(io.StringIO(content, newline=""), strict=True))
                nonempty = [(i, row) for i, row in enumerate(rows, start=1) if row]
                if nonempty:
                    expected = len(nonempty[0][1])
                    for line, row in nonempty[1:]:
                        if len(row) != expected:
                            errors.append({"kind": "ragged_csv_row", "path": relative, "line": line, "expected_columns": expected, "actual_columns": len(row)})
            except csv.Error as exc:
                errors.append({"kind": "invalid_csv", "path": relative, "detail": str(exc)})

        if path.suffix.lower() in {".md", ".markdown"}:
            markdown_files += 1
            for line, target in markdown_targets(content):
                if target.startswith(("#", "mailto:", "tel:", "data:")):
                    continue
                try:
                    parsed_target = urlsplit(target)
                except ValueError as exc:
                    errors.append({"kind": "invalid_markdown_link", "path": relative, "line": line, "target": target, "detail": str(exc)})
                    continue
                if not parsed_target.scheme and not target.startswith("//"):
                    links_checked += 1
                    if not local_target_exists(root, Path(relative), target):
                        errors.append({"kind": "broken_relative_link", "path": relative, "line": line, "target": target})

    return {
        "mode": "offline_tracked_text_integrity",
        "tracked_files_seen": len(paths),
        "text_files_read": text_files,
        "markdown_files": markdown_files,
        "json_files_parsed": json_files,
        "csv_files_parsed": csv_files,
        "svg_files_parsed": svg_files,
        "binary_or_nontext_files_skipped": binary_files,
        "relative_markdown_targets_checked": links_checked,
        "error_count": len(errors),
        "errors": errors,
        "network_calls": 0,
        "files_modified": 0,
        "yaml_semantics_checked": False,
        "markdown_fragment_targets_checked": False,
        "external_links_fetched": False,
        "scientific_interpretation_verified": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository checkout root")
    args = parser.parse_args()
    try:
        paths = tracked_paths(args.root)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"mode": "offline_tracked_text_integrity", "failed": True, "error": str(exc)}, ensure_ascii=False, indent=2))
        return 2
    result = audit(args.root, paths)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
