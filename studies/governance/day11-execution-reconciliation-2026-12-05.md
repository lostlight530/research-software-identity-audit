# Day 11 execution and custody reconciliation — 2026-12-05 UTC

**Offline reconciliation; no new acquisition, cycle, prospective cell, amendment or scientific reclassification.** Reviewed main [`7c2a726`](https://github.com/lostlight530/research-software-identity-audit/commit/7c2a726f50faadf952ec48ecf03cab01495a6205) at 2026-12-05T05:34:55.143Z. [Machine reconciliation](day11-execution-reconciliation-2026-12-05.json). Pacific Day 11 remains 2026-12-04.

## Internal execution failure

[PR #188](https://github.com/lostlight530/research-software-identity-audit/pull/188) first failed [run 47482171530](https://github.com/lostlight530/research-software-identity-audit/actions/runs/47482171530): the new Study 1 event lacked its owning `monitoring/README.md` index reference. The scientific contract guard was not the failed step. The agent created the event and daily presentation without closing the affected navigation/provenance dependencies and without running or reproducing the narrow preflight guard. The owner had to request recovery. This is an internal maintenance failure, not an external-provider outcome.

The repair added the index entry, synchronized both inventory occurrences of its blob, pinned the old index and passed [PR run 47482361662](https://github.com/lostlight530/research-software-identity-audit/actions/runs/47482361662) and [main run 47482419066](https://github.com/lostlight530/research-software-identity-audit/actions/runs/47482419066). Main's PR-only step was skipped as intended. The source-checkpoint branch `review/day11-independent-02` was read back at `af5cdd1460b6f89bc623ed6be3d5f9eb656208b1`; keep it reachable because squash merge does not retain its individual checkpoint commits in main ancestry.

## Study 1 — correction and evidence boundary

- Actual acquisition 2026-12-05T05:01:28.333Z–05:03:06.228Z falls on **2026-12-04 Pacific**. The original [monitoring event](../osf-wa5v8/day11/monitoring/2026-12-05/02-independent-periodic-recheck/README.md) and [evidence package](../osf-wa5v8/day11/evidence/2026-12-05/02-independent-periodic-recheck/README.md) use UTC/Asia-Shanghai date 2026-12-05 as folder label, contrary to the current Pacific naming convention. Preserve their original locators and bytes; the explicit date-label correction here governs interpretation. No date, source timestamp, path migration or new observation is invented.
- Replayed retained release projections against Day 8: 80/80 exact ordered ID/tag/publication/draft/prerelease matches, 50 conservative post-registration date candidates; no eligible-event adjudication or predeclared follow-up point. The 61 locator checks remain a bounded diagnostic; old 70-version cohort and supplementary scope were not re-run.
- Zenodo 9/10 complete four-counter projections equal prior retained projections; RS10 incomplete. The DOI/tag literals and DataCite findable fields are retained; no live provider usage claim.
- OpenAIRE: 10 collector `exact_doi_visible=true` values but **zero retained text DOI literals** in the ten selected-literal lists. The query contains the requested DOI; no returned-record identity is verified. Treat the boolean as collector-reported, not independently replayable response text.
- Zenodo and DataCite focal ORCID booleans do not have retained focal ORCID text in their respective selected-literal lists. Do not treat those booleans as independently verified attribution. The shared ORCID response also retains no focal latest-version DOI literal; absence is not inferred.
- SWH: 10 full-status literals, 7 exact origin literals, 3 missing explicit origin text (RS04, RS07, RS09). Do not elevate ten full-status/snapshot literals to ten exact origin confirmations or current release preservation. OpenAlex returned concept DOI candidates, not exact new-version DOI proof.

These are fidelity qualifications to the original collector projections, not a replacement acquisition. No historical bytes or original record values are rewritten.

## Study 2 — retained-record replay

All fifteen retained endpoint indexes were read and counted: 330 known primary rows, 36 complete / 229 partial / 65 endpoint error; 77 direct / 74 found-unverified / 166 unresolved / 13 not assessed. Unknown custody gaps remain excluded, not counted as zero. Both Zenodo search locators have 15/15 errors each; both Actions locators have 13/15 errors each. Transport failures do not prove provider absence.

For [Cycle 02](../osf-vshwk/cycles/cycle-2026-12-04-pst-02/README.md), verified all five current and checkpoint receipt blobs, precollection intent and its chronological precedence, all 22 manifest locator/row/source-line/blob/clock matches, and the retained source-checkpoint branch. No discrepancy in that bounded replay. The 8 project-layer and 16 nested bundles still describe one case. No independent provider verification or new acquisition occurred.

## Corrective maintenance action

The [record path conventions](../../docs/record-path-conventions.md#repository-maintenance-closure-and-preflight) now define dependency closure before PR, including both owning and daily indexes, inventory updates, immutable historical pins, source-commit reachability after squash, explicit evidence fidelity, and completion/failure recovery. Both daily templates and contributing entrypoint link to that same guidance. No new checker, scientific schema, dependencies or enforcement changes. Local checker execution was not available in this connector-only review; the offline replay and CI checks are distinct evidence classes. Any subsequent PR/main result must be verified separately.

The original failed run is retained as engineering evidence. The correction does not erase it, make the earlier diagnostic exhaustive, or convert CI success into scientific validity.
