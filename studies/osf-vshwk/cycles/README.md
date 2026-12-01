# VSHWK prospective observation-cycle ledger

**OSF Project / Study Registration pair:** [AUHJF](https://osf.io/auhjf/) / [VSHWK](https://osf.io/vshwk/) · [2026-11-26 pair crosswalk](../../osf-object-pairing-crosswalk-2026-11-26.md)

**Study:** OSF VSHWK  
**Current case:** WorkflowHub Project 490  
**Embedded lineages:** 2332 v9 (A) and 2334 v9 (B)  
**Authority:** approved Schema Response `6afdcc7108de91a0f0cefd6c`

## Cycle initiation policy

The approved protocol does **not** prescribe a fixed daily schedule, calendar interval, predetermined wave count, or fixed end date. Each cycle is initiated by a relevant public-infrastructure event or a documented full-scope research review. Its reason and manifest version must be recorded before acquisition begins.

A reporting-day label is not an acquisition timestamp. The [shared operational calendar](../../README.md#shared-daily-workspace-calendar) derives Day N automatically from the declared Pacific reporting date, without daily owner reassignment. The date label is navigation only; the daily workspaces contain substantive derived comparisons and evidence references. The [2026-12-01 reconciliation](../../operational-day-reconciliation-2026-12-01.json) maps original unassigned records to their reporting-day indexes without rewriting cycle evidence. Retain actual source clocks in UTC and Asia/Shanghai; use America/Los_Angeles only as a reporting-day label. Never backdate a cycle or inherit a previous run's source state.

## Cycle accounting

Every cycle applies its declared versioned manifest to both lineages and all eight analytical layers. Every endpoint must have either an actual attempt record or an explicit `NOT_QUERIED` / `NOT_APPLICABLE` disposition with a reason. Attempt accounting can be complete while provider retrieval remains partial or failed.

The primary analytical unit is one project × one layer × one cycle: **8 project-layer bundles** per complete cycle. The two lineages add **16 nested lineage-layer evidence bundles**, not 16 independent samples. Shared Project 490 and ORCID evidence are retained once.

## Cycle index

| Record | Reporting day | Manifest | Endpoint accounting | Disposition |
|---|---|---|---:|---|
| [Cycle 01](cycle-2026-11-23-pst-01/README.md) | 2026-11-23 America/Los_Angeles | [v1](../contract/endpoints-v1.json) | 22/22 attempted | `CYCLE_ATTEMPTS_CLOSED_WITH_UNRESOLVED_RESULTS` |
| [Cycle 02 custody-gap record](cycle-2026-11-24-pst-01/custody-gap.json) | 2026-11-24 America/Los_Angeles | Not verifiable from retained records | Unknown (`primary_endpoint_attempts: null`) | `BLOCKED_ORIGINAL_RECORDS_NOT_AVAILABLE` — not a validated cycle |
| [Day 2 independent cycle](cycle-2026-11-25-pst-01/README.md) | 2026-11-25 America/Los_Angeles | [v1](../contract/endpoints-v1.json) | 22/22 attempted; original errors retained, follow-ups separate | `CYCLE_ATTEMPTS_CLOSED_WITH_UNRESOLVED_RESULTS` |
| [2026-11-26 capture attempt 01](../capture-gaps/2026-11-26-pst-01/README.md) | 2026-11-26 America/Los_Angeles | v1 intended | Unknown; no retained endpoint ledgers | `BLOCKED_CAPTURE_ORCHESTRATION_LIMIT` — not a validated cycle |
| [2026-11-26 independent cycle 02](cycle-2026-11-26-pst-02/README.md) | 2026-11-26 America/Los_Angeles | [v1](../contract/endpoints-v1.json) | 22/22 attempted; 4 complete expected identity fields, 14 partial, 4 errors; cached dates retained | `CYCLE_ATTEMPTS_CLOSED_WITH_UNRESOLVED_RESULTS` |

Cycle 01's actual acquisition window was 2026-11-24T07:07:37.297Z–2026-11-24T07:09:58.002Z. The reporting-day label is 2026-11-23 Pacific; the actual China acquisition date is 2026-11-24.

The 2026-11-25 entry is a new, separately declared research cycle, not a reconstruction of the incomplete historical 2026-11-24 custody package. It uses fresh Day 2 source attempts rather than reusing earlier results.

## Reusable entrypoint

Use the [cycle record template](record-template.md) for future cycles. It is a structure guide only, not a research record and not an observation. Do not copy Cycle 01 results into a later cycle.

## Historical custody gap — November 24 Pacific reporting day

The separate [Cycle 02 custody index](cycle-2026-11-24-pst-01/evidence/README.md) entered main in commit [4b91ff61](https://github.com/lostlight530/research-software-identity-audit/commit/4b91ff61a7d74d38bd43671779ad1db3d36b3369), whose title calls it Day 1 evidence custody. The index itself calls the folder Cycle 02. These labels do not establish a completed observation. The pinned tree contains the index alone, not its listed source ledgers, original precollection intent, outcome index or summary. The November 25 review found no recovery branch or PR; historical acquisition clocks and attempt count remain unknown.

See the [machine-readable custody-gap record](cycle-2026-11-24-pst-01/custody-gap.json). Disposition: `BLOCKED_ORIGINAL_RECORDS_NOT_AVAILABLE`. This is **not a validated cycle**, not a new observation, and not an endpoint failure count. The original index is retained unchanged. Restore the exact original records with provenance if they become available; no later read may be substituted or backdated. A separately initiated future review uses its own actual clocks and manifest.

## Historical task-day label correction — 2026-11-25

This section preserves the earlier owner clarification and its original wording. It is not the current calendar-navigation rule: the later shared calendar supersedes the owner-label requirement for folder attribution only. The historical Day 1 recovery task remains Day 1 as originally clarified.

The owner clarified that the Cycle 02 custody review and [PR #148](https://github.com/lostlight530/research-software-identity-audit/pull/148) merge at 2026-11-25 01:35–01:36 America/Los_Angeles were still part of operational **Day 1**. The current task day is now **Day 2**. The earlier assistant incorrectly inferred Day 2 from the Pacific calendar date alone. Operational task-day labels are owner-supplied workflow labels; they are distinct from cycle IDs, reporting-day dates, and acquisition timestamps, and one task day may span calendar dates. See the append-only [machine-readable task-day correction](corrections/task-day-label-correction-2026-11-25.json).

The `BLOCKED_ORIGINAL_RECORDS_NOT_AVAILABLE` disposition remains for the Day 1 recovery attempt. The owner confirms the local remote-device access path was offline during that attempt. This is an access-path limitation, not evidence that the original records never existed or are globally unavailable. The exact device-status timestamp and raw status output were not retained; no more precise historical claim is made. The existing custody-gap record, original index blob, Pacific reporting-day field, and all acquisition-time unknowns remain unchanged. No Day 2 observation was created by this correction.

## 2026-11-26 precollection gate and capture custody gap

[Startup gate review](../../startup-gate-review-2026-11-26.json) records the fixed-ten public release candidate checks and two lineage source changes without adding Study 1 prospective cells. [Capture attempt 01](../capture-gaps/2026-11-26-pst-01/README.md) preserves an orchestration-limit custody gap; it is not a validated cycle and its attempted endpoint count is unknown. [Independent cycle 02](cycle-2026-11-26-pst-02/README.md) has its own intent and newly recorded attempts (UTC 08:10:03.138–08:10:59.971), with dated extractor representations explicitly distinguished from contemporaneous live origin evidence. It does not replace attempt 01. No owner task-day number was originally assigned; [Day 3](../day3/README.md) is the calendar navigation.

## Owner-declared Day 3 independent review

[2026-11-26 Pacific cycle 03](cycle-2026-11-26-pst-03/README.md) is separately initiated by documented full-scope review under manifest v1. Its 22 primary endpoint attempts are accounted for, with 2 complete expected-field responses, 16 partial and 4 errors. It does not relabel, replace or backfill either earlier same-date attempt. See [Day 3](../day3/README.md).

## Owner-declared Day 4 independent review

[2026-11-27 Pacific cycle 01](cycle-2026-11-27-pst-01/README.md): 22/22 primary attempts, {"RESPONSE_COMPLETE":2,"RESPONSE_PARTIAL":16,"ENDPOINT_ERROR":4}. Separate full-scope review; no prior cycle backfill.

## Owner-declared Day 5 independent review

[2026-11-28 Pacific cycle 01](cycle-2026-11-28-pst-01/README.md): 22/22 primary attempts, {"RESPONSE_COMPLETE":2,"RESPONSE_PARTIAL":16,"ENDPOINT_ERROR":4}. Separate full-scope review.

## Day 5 — independent review 02, 2026-11-28 Pacific (original task-day unassigned)

[Cycle 02](cycle-2026-11-28-pst-02/README.md): separate owner-requested review; 22/22 attempts, 2 complete, 16 partial, 4 errors. Acquisition November 29 UTC / Asia-Shanghai. Three verified batch checkpoints, no earlier cycle reused or repaired. No calendar-based cycle trigger.

## Day 6 — independent review 01, 2026-11-29 Pacific (original task-day unassigned)

[Cycle](cycle-2026-11-29-pst-01/README.md): owner-requested full-scope review, manifest v1, 22/22 primary attempts, 2 complete, 16 partial, 4 errors; verified 6+8+8 checkpoints. New supplementary scheduled and push execution evidence retained independently. No prior cycle backfill or calendar trigger.

## Day 7 — independent review 01, 2026-11-30 Pacific (original task-day unassigned)

[Cycle](cycle-2026-11-30-pst-01/README.md): owner-requested full-scope review; manifest v1, 22/22 primary attempts, 2 complete, 16 partial, 4 errors; verified 6+8+8 receipt checkpoints. Four new supplementary lifecycle runs, independently retained; primary errors remain. No calendar trigger or backfill.

## Day 7 — independent review 02, 2026-11-30 Pacific (original task-day unassigned)

[Cycle](cycle-2026-11-30-pst-02/README.md): owner-requested review after release checkpoint; 22/22 attempted, {"RESPONSE_COMPLETE":2,"ENDPOINT_ERROR":6,"RESPONSE_PARTIAL":14}; three verified checkpoints. Supplementary workflow/run metadata retained independently; no prior cycle backfill.

## Day 7 — independent review 03, 2026-11-30 Pacific (original task-day unassigned)

[Cycle](cycle-2026-11-30-pst-03/README.md): owner-requested final review after #171; 22/22 attempted, {"RESPONSE_COMPLETE":2,"RESPONSE_PARTIAL":16,"ENDPOINT_ERROR":4}; three verified checkpoints. YAML-aware connector interpretation prevents two prior parser failures without overwriting them. No calendar trigger or backfill.

## Day 8 — independent review, 2026-12-01 Pacific (original task-day unassigned)

[Cycle 01](cycle-2026-12-01-pst-01/README.md): owner-requested full-scope review, 22/22 attempts, 2 complete, 16 partial, 4 errors. Four primary checkpoints and supplementary two new scheduled executions; no calendar trigger or historical backfill.


Reporting-day research reports and machine summaries: [Day 5](../day5/README.md), [Day 6](../day6/README.md), [Day 7](../day7/README.md), [Day 8](../day8/README.md). These reports add no cycles; the November 29 scoped gate is retained under [Day 6](../day6/gate-review-2026-11-29-pst-02.json) with the [byte-preserving path migration](../../day-package-path-migration-2026-12-01.json).
