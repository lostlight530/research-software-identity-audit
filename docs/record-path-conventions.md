# Record path and ownership conventions

This document governs current repository presentation paths. It does **not** amend either OSF registration or change the scientific contract. The source-era `monitoring/NAMING.md` is preserved byte-for-byte at `history/documentation/record-path-conventions.source.md`.

## Current execution and evidence surfaces

Use the [shared operational calendar](../studies/README.md#shared-daily-workspace-calendar): Day N is the local calendar-date difference between the declared America/Los_Angeles reporting date and 2026-11-23 (Day 0, formal research observation start for both studies). Derive the navigation day without a new owner assignment; index actual work, gates or explicit non-execution separately. Never infer acquisition from a folder. Study 1 captures use the matching dayN workspace. November 29–December 1 packages were physically relocated from Day 5 to Day 6–8 with byte-identical blobs and an [append-only path migration](../studies/governance/day-package-path-migration-2026-12-01.json); the earlier [navigation reconciliation](../studies/governance/operational-day-reconciliation-2026-12-01.json) remains a historical source reference. Resolve original embedded paths using the exact old_path → new_path mapping or its pinned source commit. Study 2 day workspaces retain their own reports, derived summaries, evidence indexes and any day-scoped supplementary/gate records; cycle evidence remains canonical under cycles/ without duplication.

A completed daily review must contain substantive `README.md`, `summary.json` (derived only, with original record refs and actual clocks), and `evidence/README.md` plus the applicable monitoring/cycle entries, intent, receipts, unresolved states and bounded comparison. If only a gate or non-execution is supported, explicitly state that instead of inventing a full package. A presentation-only reconciliation may align existing day packages without changing source-era acquisition records. Preserve any superseded report, summary and index at an explicitly pinned commit and Git blob, and retain original historical source paths and clocks.

For Study 1, a full end-to-end review is the preferred operational path, not an evaluation standard for the study, researcher or agent, nor a condition of research validity. Preserve partial work and judge claims by their supporting evidence and scope; provider outcomes, prospective inclusion and internal human–agent follow-through are distinct. See the [Study 1 closure distinction](../studies/osf-wa5v8/README.md#review-closure). These entrypoints are a presentation and custody convention, not a research quality score or a demand for exhaustive daily acquisition.

| Surface | Current path | Ownership |
|---|---|---|
| Study 1 daily diagnostic work | `studies/osf-wa5v8/dayN/monitoring/YYYY-MM-DD/NN-event/` | Day-scoped operational diagnostics; each day has its own index |
| Study 1 daily retained evidence | `studies/osf-wa5v8/dayN/evidence/YYYY-MM-DD/NN-event/` | Evidence packages belonging to that Study 1 day |
| Study 2 cycles | `studies/osf-vshwk/cycles/cycle-YYYY-MM-DD-pst-NN/` | Independent event/review-initiated cycle contract and evidence |
| Eligible prospective raw observations | `observations/raw/` | Only records satisfying the frozen OSF eligibility and schedule contract |
| Derived observations | `observations/derived/` | Reproducible derivations linked to eligible raw observations |
| Cross-cutting provenance | `provenance/` | Active provenance, source attribution and correction policy |

Study 1 daily folders are navigation/operational workspaces, not automatically scheduled prospective timepoints. Study 2's cycle folders follow its separate approved event- or documented-review-initiated protocol. A date label or directory name never substitutes for an actual source retrieval timestamp or eligibility determination.

Shared study governance records belong in `studies/governance/`, not loose at `studies/` root. See the [governance index and exact relocation map](../studies/governance/README.md). Original source-era paths and pinned historical bytes retain their meaning; new presentation references use current paths. No scientific observation or contract change is implied.

## Calendar-year continuity | 2027 年接续

The current `dayN` and `cycle-YYYY-MM-DD-pst-NN` paths are calendar-continuous rather than annual namespaces. Retain all existing 2026 files and archive locations in place. Use 2027 dates only for the actual declared Pacific reporting or cycle date; a late ingestion or correction of an existing 2026 record retains its source identity and date. Day 39 starts on 2027-01-01 Pacific (08:00 UTC / 16:00 Asia/Shanghai). Create complete daily or cycle directories only when supported by actual evidence, using the applicable conventions above. Neither the local year change nor a directory handoff authorizes a new acquisition, prospective inclusion, cycle, or OSF revision.

## Historical archive paths — no new acquisitions

| Historical path | Former path | Meaning |
|---|---|---|
| `history/diagnostics/YYYY-MM-DD/NN-event/` | root `monitoring/YYYY-MM-DD/NN-event/` | Retained pre-eligibility, diagnostic and retrospective records |
| `history/evidence/YYYY-MM-DD/NN-event/` | root `evidence/YYYY-MM-DD/NN-event/` | Retained source-response, projection, manifest and reconciliation packages |
| `history/documentation/` | `docs/history/` | Dated repository audits, governance and method reviews |
| `history/repository-inventory/` | `docs/repository-inventory/` | Pinned point-in-time repository inventories |

These locations are frozen archive surfaces. Do not create a new daily capture under `history/diagnostics/` or `history/evidence/`. Current Study 1 daily material belongs under its `studies/osf-wa5v8/dayN/` scope; Study 2 records belong under `studies/osf-vshwk/`. The root `baseline/` remains the canonical frozen historical baseline and is intentionally not merged into the generic archive.

## Event naming and file roles

- `YYYY-MM-DD` is the declared source observation/capture reporting date (Pacific for current daily study workspaces), **not** ingestion, PR merge or CI time; preserve original historical date labels and actual UTC / Asia-Shanghai source clocks
- `NN` orders event packages within the owning day; it is **not** a prospective wave or analytical unit
- A retained `history/evidence/YYYY-MM-DD/NN-slug/` package reuses the matching `history/diagnostics/` event identity when the two surfaces are paired. The evidence archive may contain only a subset, so ordinal gaps and first entries above `01` are expected; never renumber evidence packages independently
- Use lowercase kebab-case for event slugs and research record filenames
- Do not use `latest`, `current` or `final` as canonical long-lived path-state markers
- Preserve an original source's self-label inside its source record; do not promote a label such as “Wave 3 final” into contract authority

| Canonical name | Role |
|---|---|
| `README.md` | Human-readable record entrypoint; at an archive root, the current navigation index |
| `README.source.md` | Byte-preserved source-era index or document; historical reference only, not the current navigation entrypoint |
| `record.yaml` / `record.json` | Bounded machine summary; do not keep competing machine summaries in one event |
| `source.md`, `source-01-*.md` | Preserved source identity and claims |
| `verification.md` | Independent verifier's procedure and outcomes |
| `reconciliation.md` | Attributed correction/addendum; preserve the source record |
| `capture-summary.json` | Derived retained-capture counters and scope |
| `*-statistics.csv`, `*-delta.csv`, `*-routes.csv` | Domain-specific tabular products |
| `capture-manifest.json` | Endpoints, capture timestamps, status and raw-response digests |
| `artifact-manifest.json` | Published package paths and expected byte digests |
| `raw-responses.tar.gz` | Byte-preserved compressed raw-response evidence |
| `offline-verification.json` | Local verification report, not a GitHub runner result |

Historical `record.yaml` and `record.json` variants remain accepted. An explicitly offline replay-only directory may have a README without a machine record if it creates no new measurement. Do not convert or rename historical serialized artifacts for visual uniformity.

## Provenance and migration rules

1. Keep source observation date, actual retrieval timestamp, derived compilation timestamp, Git commit time and OSF study event date as independent provenance fields
2. Do not backdate a fresh API read into an older event directory
3. Preserve original source bytes, source identity, retrieval clocks, response conditions, digests and correction history
4. A historical path change requires an append-only old-path → new-path map and original Git blob identities
5. Historical path strings inside old records, inventories and artifact manifests remain source assertions. Resolve them through the migration map or an explicit compatibility resolver; do not silently rewrite original records
6. A Git blob proves source-byte custody at a Git revision, not independent platform authenticity or scientific validity

The [October 8 path migration](../history/migrations/monitoring-path-migration-2026-10-08.csv) and [November 26 archive consolidation](../history/migrations/path-migration-2026-11-26.csv) preserve their respective path/identity mappings. The earlier [November 25 documentation migration](../history/migrations/path-migration-2026-11-25.csv) remains a historical record. The [December 2 scholarly/provenance migration](../history/migrations/path-migration-2026-12-02.csv) preserves ten source blobs and their original locators. The [study-runtime provenance review](../history/documentation/study-runtime-provenance-2026-12-02.md) records why dated study custody files remain in their owning workspace.

## Research boundary

The path convention does not change RS01–RS10, the six analytical infrastructure layers, the seven operational platforms, the 60 preregistered object-layer units, the 70 possible platform checks, the frozen baseline cutoff, or either OSF registration. CONTROL is not RS11. A directory, checker pass, source response or GitHub path does not establish prospective eligibility.


<a id="daily-package-presentation-format-day-1-onward"></a>

## Daily package presentation format (Day 0 onward)

Daily reports and derived summaries identify the fixed formal research observation start (Pacific Day 0, 2026-11-23) independently from their reporting date, actual acquisition clocks and dataset inclusion. Cross-study status and progress summaries describe each study's actual research work, evidence and supported findings on equal terms. Report original prospective dataset inclusion separately; it is not a research-start, completion or validity rating. Keep genuine inclusion counts and gate states in their owning records, without promoting or rewriting historical observations. The derived summary's `observation_program_start` is descriptive presentation metadata, not a new scientific schema or eligibility decision. Preserve superseded presentation blobs at their original commit.

Use the same three entrypoints in each existing `dayN/` workspace of each study: `README.md`, `summary.json`, `evidence/README.md`. The report contains Research status and scope, Results and comparison, Evidence and provenance, and Limitations and disposition. The evidence index enumerates every retained local source file and explicitly associated canonical cycle/gate/custody record, without copying them. Use the same `daily_package` object in each `summary.json` with `format_version`, `status`, `work_scope`, `results`, `comparison` (interpretation and source records), `limitations`, `acquisition`, `source_records`, `source_inventory`, `original_presentation`, `aligned_at_utc`, and `source_commit`. Preserve original summary fields and study-specific record shapes. Source refs carry repo-relative `path` and `git_blob_sha`; when a presentation file was superseded, additionally pin `commit` rather than asserting that the original bytes remain at the current path. Actual per-source/per-cycle windows stay separate; null with an explanatory note is allowed when no single window is supported or applicable. The inventory is custody accounting, not a scientific denominator.

Day 0–11 have been aligned using retained sources; Day 0 retains its original Asia/Shanghai event-folder labels and canonical source-era cycle format. Its daily projection explicitly maps older source fields, without rewriting its relocated source records. No empty placeholder file or invented capture is required for governance-only days, blocked records or scoped gates. Unknown attempt counts stay null. Keep original receipt names, event IDs, cycle IDs, nested paths and source serialization, even when they differ by acquisition method. Do not create duplicate raw ledgers solely for visual symmetry. The [daily package advisory checker](../tools/check_daily_packages.py) checks presentation, syntax, names and retained references without changing either study's scientific guard.


### New daily reports versus later reconciliation

For a first daily report, keep `original_presentation: []` and `aligned_at_utc: null`; `source_commit` identifies the actual committed source-record snapshot. The report and summary may describe real new acquisition, but the presentation itself does not execute it (`acquisition.new_acquisition_by_alignment: false`). For a later reconciliation, pin each superseded presentation file by commit/path/blob and record the actual `aligned_at_utc`. Do not manufacture an alignment clock for a fresh report. A gate-only or blocked day has its own substantive gate/custody/non-execution record and evidence inventory; zero validated reviews does not imply zero source attempts. A day without an executed review need not be manufactured by the calendar.

For Study 2, the daily summary must enumerate every retained canonical cycle summary for its reporting date and include all files in each associated cycle directory in its evidence inventory. Copy the canonical cycle's reported counts, time windows and classifications exactly as a derived projection; the separate Study 2 validator owns scientific/manifest semantics. Do not force a future incomplete cycle to have 22 attempted endpoints merely to match earlier cycles. The Day 0–8 historical checks preserve their recorded accounting.

Daily custody validation recursively checks explicit path/git_blob_sha references throughout each complete daily machine summary (including nested projections and repeated references); it reports verified current references, verified historical pins, unavailable pins and errors separately. Reference occurrences are not independent files or evidence items. Missing historical commits are a partial verification (nonzero advisory exit), never a successful revalidation. CI checks out full reachable Git history so older commit:path references can be verified offline by the checker. Full checkout does not establish provider authenticity or make this advisory check a scientific gate.

## Repository maintenance closure and preflight

This is an internal repository-maintenance procedure, not an amendment to either scientific contract, a new research eligibility gate, or a requirement to collect all sources successfully. Preserve partial and blocked research as such. The [Day 11 execution reconciliation](../studies/governance/day11-execution-reconciliation-2026-12-05.md) documents the motivating failed index check and additional fidelity qualifications.

1. Before acquisition, read fresh main, open PRs, owning templates/contracts and the actual applicable checkers. Derive the Pacific reporting date and event identity; declare the bounded scope and record the affected paths and dependencies (including parent indexes) before constructing the package. Review retained work for that date separately across Study 1, Study 2 and broader infrastructure diagnostics; identify executed, unverified and out-of-scope work without treating a merged package or a calendar label as evidence of coverage elsewhere. A fresh review is a separate acquisition with its own scope and clocks, not a replacement for earlier work.
2. Commit and read back the precollection intent and each bounded evidence checkpoint separately, with sufficient budget for custody. Retain original failures and unknown counts. Minimized receipt projections must retain the exact necessary field text for each positive literal claim; a collector boolean with no retained supporting text is explicitly collector-reported / not independently replayable. Do not infer absence from an omitted excerpt.
3. Before daily presentation, close the owning paths: Study 1 matching monitoring/evidence event, exactly one machine record, and the owning `dayN/monitoring/README.md` event link; Study 2 canonical cycle package, immutable manifest scope and cycle ledger. Then update the day report, daily summary and evidence index, all affected study-level navigation and any repeated inventory references. Enumerate the final candidate tree, not merely files just written. Verify every changed current path/blob reference, pin superseded presentation bytes by commit/path/blob, and keep source checkpoints reachable after squash (retain the source branch or an explicit durable ref; do not delete it while needed). A retained branch alone does not guarantee that a later Actions checkout contains the original commit: verify exact pins in CI and preserve main ancestry where required. The [December 10 recovery PR #206](https://github.com/lostlight530/research-software-identity-audit/pull/206) illustrates this distinction. Where a historical pin must be reachable through main ancestry, use a separately justified ancestry-preserving merge as documented in the [December 7 custody recovery](../studies/governance/README.md#evidence-custody-recurrence-and-ancestry-retention--2026-12-07-utc). Verify the exact original commit/path/blob, parent ancestry and unchanged protected scientific bytes before and after merge; this is a custody exception, not a general change to the merge strategy. Keep actual UTC/Asia-Shanghai source clocks distinct from Pacific paths. Preserve any legacy date-label deviation explicitly, never silently rename historical evidence.
4. Before opening PR, inspect the complete base-to-candidate diff and run the existing surface-appropriate checks against the actual candidate tree. For a new dated event, run the narrow guard with the exact PR base SHA; for daily closure run the daily package checker and relevant study validator. In a connector-only runtime, reproduce the narrow guard's actual base/head path-set and parent-index predicates, and replay changed receipt/inventory references; label this as an equivalent bounded preflight, not execution of Python or a full local validation. If a check cannot be executed or reproduced, say so; use PR CI for the remaining validation and do not claim PASS prematurely.

```bash
python -B tools/check_new_record_entrypoints.py --base "$PR_BASE_SHA"
python -B tools/check_daily_packages.py
python -B tools/check_vshwk_contract.py
python -B tools/check_wa5v8_runtime.py
```

Here `PR_BASE_SHA` is the actual verified base commit; run the study-specific commands only for their affected surfaces. See [validator usage](../tools/README.md). Existing advisory/strict semantics are unchanged. A shallow or unreachable pin is partial custody verification, not success.

5. Open a reviewable PR only after package accounting is closed or limitations explicitly stated. Check the exact head's CI logs (including advisory outcome table), mergeability, absence of contract drift and checkpoint reachability under the chosen merge method; fix internal failures on the same branch without rewriting source evidence, weakening checkers or requiring an owner prompt for routine recovery. After merge, verify main and its CI. If execution is interrupted or a failure cannot be repaired, report the actual checkpoint, blocker, outstanding action and unmerged/unverified state; never report completion just from file creation, PR creation, or a green top-level badge.

Package closure means dependency integrity and honest accounting, not a perfect scientific result. File and documentation conformance is assessed separately under the [CONTROL asset maintenance index](control-asset-maintenance.md#5-current-maintenance-decisions). No new observation is created by navigation, reconciliation or validation.

