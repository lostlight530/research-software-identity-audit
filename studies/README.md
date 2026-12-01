# Two independent OSF study pairs — one shared GitHub CONTROL repository

The public repository `lostlight530/research-software-identity-audit` is the only mutable research-control/evidence repository in this workflow. The ten fixed source repositories and all external scholarly platforms remain read-only research targets. Each of the two studies has one OSF public Project and one separate OSF Study Registration: **2 Project records + 2 Registration records = 2 study pairs, not 4 studies**. See the [2026-11-26 OSF object-pair crosswalk](osf-object-pairing-crosswalk-2026-11-26.md).

## Shared daily workspace calendar

Owner-confirmed reporting timezone: `America/Los_Angeles`. Day 0 = 2026-11-23; Day 1 = 2026-11-24; Day 2 = 2026-11-25. The same calendar applies to both independent study workspaces. For any declared Pacific reporting date, `Day N = (reporting_date - 2026-11-23).days` using local calendar dates (not elapsed 24-hour periods). Derive the navigation label automatically; no daily owner reassignment is required. Use that day's index for new work even if the day contains only a gate, no acquisition, or several separate reviews. Preserve actual acquisition clocks and original owner task labels; do not infer a review occurred from the calendar. If a reporting date is unknown, retain the uncertainty. See the [2026-12-01 append-only operational reconciliation](operational-day-reconciliation-2026-12-01.json) for the former unassigned records. This is navigation only, not a change to the previously recorded November 25 owner clarification or either scientific protocol. Original source labels (including Asia/Shanghai dates), acquisition clocks, and Git timestamps remain unchanged. Later maintenance, migration, CI, and documentation are not new research acquisitions. At the earlier pre-acquisition review the owner confirmed no new Day 2 acquisition **yet**. Subsequent fresh, independently recorded Day 2 checks now exist under both study namespaces; this does not backdate an earlier acquisition or promote diagnostics to formal prospective cells. This calendar clarification supersedes the operational task-day interpretation in PR #149 for daily folder attribution only; it does not alter historical records or scientific eligibility.

## Daily workspace index — both studies, separate records

The shared Day labels are an **operational calendar**, not a shared research wave. Each link opens that study's own research report. For completed reviews, maintain a substantive daily report, machine-readable summary, evidence index, and bounded comparison to the immediately preceding comparable review. Study 1 retains actual dated monitoring/evidence packages under the matching day; Study 2 keeps canonical cycle ledgers under `cycles/` and derives its day-level summaries without duplicating source receipts. A folder or navigation-only README does not prove that a complete research package exists.

**2026-12-01 content reconciliation:** Day 5–8 now have separate daily reports and machine summaries based on seven retained diagnostics and seven independently initiated cycles. The [path migration](day-package-path-migration-2026-12-01.json) relocates 133 existing files by exact blob identity, including both November 29 gate receipts; no source re-acquisition, retrospective promotion or new scientific cycle. The earlier [navigation-only reconciliation](operational-day-reconciliation-2026-12-01.json) is preserved; its source-era paths resolve through the migration ledger.

| Reporting day | Pacific date | Study 1 — wa5v8 Project / 5b329 Registration | Study 2 — AUHJF Project / VSHWK Registration | Reading boundary |
| --- | --- | --- | --- | --- |
| **Day 0** | 2026-11-23 | [Day 0 record](osf-wa5v8/day0/README.md) — retained diagnostic packages; original source labels and acquisition clocks remain intact | [Day 0 index](osf-vshwk/day0/README.md) → [Cycle 01](osf-vshwk/cycles/cycle-2026-11-23-pst-01/README.md) — 22/22 attempts: 4 complete, 9 partial, 9 endpoint errors | VSHWK's Pacific reporting date is Nov 23; its actual acquisition window is Nov 24 UTC / Asia-Shanghai |
| **Day 1** | 2026-11-24 | [Day 1 record](osf-wa5v8/day1/README.md) — approved-contract authority alignment; no separate external acquisition asserted | [Day 1 index](osf-vshwk/day1/README.md) → [Cycle 02 custody gap](osf-vshwk/cycles/cycle-2026-11-24-pst-01/custody-gap.json) — original records unavailable; endpoint count and acquisition window unknown | `BLOCKED_ORIGINAL_RECORDS_NOT_AVAILABLE`; not a validated cycle, not zero attempts, and not an endpoint-failure count |
| **Day 2** | 2026-11-25 | [Day 2 record](osf-wa5v8/day2/README.md) — 81 source-check rows; bounded diagnostic; zero scheduled prospective cells | [Day 2 index](osf-vshwk/day2/README.md) → [independent Cycle 2026-11-25](osf-vshwk/cycles/cycle-2026-11-25-pst-01/README.md) — 22/22 attempts: 2 complete, 16 partial, 4 endpoint errors | New independent content; unresolved results remain unresolved; no Day 1 evidence is substituted |
| **Day 3** | 2026-11-26 | [Day 3](osf-wa5v8/day3/README.md) — diagnostic and gate, zero prospective cells | [Day 3](osf-vshwk/day3/README.md) — separate capture gap and cycles 02/03 | Same-date records remain distinct |
| **Day 4** | 2026-11-27 | [Day 4](osf-wa5v8/day4/README.md) — bounded diagnostic | [Day 4](osf-vshwk/day4/README.md) — independent cycle and supplementary evidence | No shared wave |
| **Day 5** | 2026-11-28 | [Day 5](osf-wa5v8/day5/README.md) — two diagnostics ([summary](osf-wa5v8/day5/summary.json)) | [Day 5](osf-vshwk/day5/README.md) — cycles 01/02 ([summary](osf-vshwk/day5/summary.json)) | Second reviews use Nov 29 UTC/Shanghai clocks |
| **Day 6** | 2026-11-29 | [Day 6](osf-wa5v8/day6/README.md) — retained diagnostic and separate gate ([summary](osf-wa5v8/day6/summary.json)) | [Day 6](osf-vshwk/day6/README.md) — cycle 01 and separate gate ([summary](osf-vshwk/day6/summary.json)) | Physical Study 1 day package and two gate receipts reconciled; source bytes unchanged |
| **Day 7** | 2026-11-30 | [Day 7](osf-wa5v8/day7/README.md) — three separate diagnostics ([summary](osf-wa5v8/day7/summary.json)) | [Day 7](osf-vshwk/day7/README.md) — three separate cycles ([summary](osf-vshwk/day7/summary.json)) | No duplicate acquisition or retrospective promotion |
| **Day 8** | 2026-12-01 | [Day 8](osf-wa5v8/day8/README.md) — retained diagnostic ([summary](osf-wa5v8/day8/summary.json)) | [Day 8](osf-vshwk/day8/README.md) — cycle 01 ([summary](osf-vshwk/day8/summary.json)) | Zero new scientific units from content reconciliation |

**2026-11-26 Pacific — earlier separate review (original task-day label unassigned; indexed under Day 3):** [Startup gate review](startup-gate-review-2026-11-26.json) retains release candidates for Study 1 (zero prospective cells added) and Study 2 event evidence. Study 2 [capture attempt 01](osf-vshwk/capture-gaps/2026-11-26-pst-01/README.md) remains blocked with unknown attempt count. The [independent cycle 02](osf-vshwk/cycles/cycle-2026-11-26-pst-02/README.md) retains 22/22 new attempt receipts (4 complete expected identity-field responses, 14 partial, 4 errors); dated extractor representations do not establish fresh origin state.

**Protocol boundary:** Study 1 daily workspaces do not themselves create eligible scheduled prospective timepoints. Study 2's approved protocol initiates cycles from a relevant public-infrastructure event or a documented full-scope review; it prescribes no fixed daily interval or wave count. A Day label never replaces an actual UTC / Asia-Shanghai acquisition timestamp.


## Study 1 — Research software identity propagation

- Public Project: [OSF wa5v8](https://osf.io/wa5v8/) · Project DOI [10.17605/OSF.IO/WA5V8](https://doi.org/10.17605/OSF.IO/WA5V8) · DataCite Work type `Project` (DOI registered 2026-10-31 in the supplied Works listing)
- Study Registration: [OSF 5b329](https://osf.io/5b329/) · Registration DOI [10.17605/OSF.IO/5B329](https://doi.org/10.17605/OSF.IO/5B329) · DataCite Work type `Study Registration` (DOI registered 2026-10-05 in the supplied Works listing)
- Daily research template: [Study 1 release-trigger and scheduled-observation gate](osf-wa5v8/daily-research-template.md)
- **Current approved revision:** [Schema Response 6afdcc3a7fb0a89b0e3dd7e4](https://api.osf.io/v2/schema_responses/6afdcc3a7fb0a89b0e3dd7e4/), submitted 2026-11-18T18:58:21.950303Z, approved
- **Formal design status:** registered prospective longitudinal repeated-measures observational study; the current approved response clarifies the operational scope and RSIA's supporting role
- Sample: fixed objects RS01–RS10
- Analytical frame: six infrastructure layers × ten objects = 60 object-layer units per eligible observation timepoint
- Operational platform scope: seven platforms; OpenAIRE and OpenAlex are separate platforms within the single discovery_graph layer, so 70 possible platform checks do not replace the 60-unit analytical denominator
- Registered timing rule: begin after the first eligible post-registration fixed-corpus release event; observe at predefined follow-up points; stop after the final preregistered point has been attempted across all ten objects and six layers. Failed or unresolved attempts do not extend the window
- The 2026-11-18 approved revision explicitly makes no change to the observation schedule. The current structured response does not enumerate numerical offsets; this operational-detail boundary does **not** downgrade the formal OSF prospective registration
- Public project: [OSF wa5v8](https://osf.io/wa5v8/overview)
- Daily operational runtime: [wa5v8 Day folders](osf-wa5v8/README.md). Root-level `contract/` remains canonical and the frozen baseline remains under `baseline/`; former root-level diagnostics/evidence are archived under `history/`. Current daily records remain in the wa5v8 day workspace, while conditional `observations/` retains its prospective role. The original Asia/Shanghai November 24 packages (Pacific Day 0) were relocated with an explicit map. Day 1 contains the approved-contract alignment from PR #147; the current revision crosswalk is physically held in that day.
- Monitoring/diagnostic records remain a distinct evidence class and are not silently promoted into the prospective dataset
- Current authority crosswalk: [2026-11-18 approved revision](osf-wa5v8/day1/contract/osf-approved-revision-2026-11-18.md)
- **Day 2 independent work:** [new bounded seven-platform diagnostic, source ledgers and concept/version DOI crosswalk](osf-wa5v8/day2/README.md) — new source attempts, not yesterday's values or a declared scheduled prospective observation

## Study 2 — Open research workflow identity

- Public Project: [OSF AUHJF](https://osf.io/auhjf/overview) · Project DOI [10.17605/OSF.IO/AUHJF](https://doi.org/10.17605/OSF.IO/AUHJF) · DataCite Work type `Project` (DOI registered 2026-11-12 in the supplied Works listing)
- Study Registration: [OSF VSHWK](https://osf.io/vshwk/overview) · Registration DOI [10.17605/OSF.IO/VSHWK](https://doi.org/10.17605/OSF.IO/VSHWK) · DataCite Work type `Study Registration` (DOI registered 2026-11-12 in the supplied Works listing)
- Daily research template: [Study 2 trigger-surveillance and cycle-initiation gate](osf-vshwk/daily-research-template.md)
- Public Project Description: the owner-confirmed OSF Project Description snapshot is preserved verbatim in [public-project-description.md](osf-vshwk/public-project-description.md). The supplied DataCite Commons Work description for AUHJF is a separate metadata representation naming Project 490 / lineages 2332 v9 and 2334 v9 while retaining the three-wave phrase; source-field equivalence and synchronization time are unknown. Neither description is the current approved VSHWK protocol. See the [pair crosswalk](osf-object-pairing-crosswalk-2026-11-26.md).
- Current protocol authority: approved amendment Schema Response [6afdcc7108de91a0f0cefd6c](https://api.osf.io/v2/schema_responses/6afdcc7108de91a0f0cefd6c/), submitted 2026-11-18T18:58:20.050020Z
- Registration-page metadata was subsequently updated at `2026-11-24T12:00:17.626133Z` UTC (2026-11-24 20:00:17.626 Asia/Shanghai); this metadata update is not a new schema amendment
- Current case: one WorkflowHub Project 490 case with paired embedded lineages 2332 v9 (welcome-to-github) and 2334 v9 (zero-entropy-lab); 2347 v2 remains historical context only
- Per complete cycle: eight project-layer bundles and sixteen nested lineage-layer evidence bundles; the sixteen nested bundles are not independent samples
- Operational endpoint contract: immutable [manifest v1](osf-vshwk/contract/endpoints-v1.json), 22 bounded endpoints across all eight layer categories
- Timing: event- or documented-review-initiated cycles; no predetermined calendar interval, fixed wave count, or fixed end date
- Full entrypoint: [Study 2 contract, scope crosswalk, cycle ledger and Cycle 01 report](osf-vshwk/README.md)
- **Day 2 independent work:** [newly declared full-scope Cycle 2026-11-25 and exact 22-endpoint evidence accounting](osf-vshwk/day2/README.md), without replacing or repairing the historical Cycle 02 custody gap

## Non-merging rule

Shared GitHub repository identities, contributors, or control-repository custody do not merge the two studies' scientific objects, sample counts, endpoint contracts, provenance streams, or analytical denominators. Historical evidence may be cited across studies only with its original producer identity, actual acquisition clocks, direct relationship evidence, and study-specific eligibility classification.

## Day 3 — owner-declared operational review

- [Study 1 Day 3](osf-wa5v8/day3/README.md): bounded diagnostic, no applicable predeclared schedule and zero prospective cells.
- [Study 2 Day 3](osf-vshwk/day3/README.md): independent documented full-scope review, cycle 03, with 22 endpoint attempts and unresolved results.
