# Study 2 daily research template — Project AUHJF / Registration VSHWK

> **Template only.** This file is not a cycle, observation, endpoint attempt, or research result. A Pacific reporting-day label is a navigation label, not a cycle trigger or acquisition timestamp.

## 1. Study identity and authority

- **OSF Project:** [AUHJF](https://osf.io/auhjf/) · Project DOI [10.17605/OSF.IO/AUHJF](https://doi.org/10.17605/OSF.IO/AUHJF)
- **OSF Study Registration:** [VSHWK](https://osf.io/vshwk/) · Registration DOI [10.17605/OSF.IO/VSHWK](https://doi.org/10.17605/OSF.IO/VSHWK)
- **Retained approved authority (verify current revision history separately):** Schema Response [6afdcc7108de91a0f0cefd6c](https://api.osf.io/v2/schema_responses/6afdcc7108de91a0f0cefd6c/)
- **Project / Registration pair:** [2026-11-26 OSF object crosswalk](../governance/osf-object-pairing-crosswalk-2026-11-26.md)
- **Study contract:** [contract/README.md](contract/README.md)
- **Immutable endpoint manifest:** [contract/endpoints-v1.json](contract/endpoints-v1.json)
- **Cycle record template:** [cycles/record-template.md](cycles/record-template.md)

## 2. Daily gate — a day is not a cycle

**Formal research observation start: Pacific Day 0 (2026-11-23).** Retain this fixed start in each daily report and derived summary, distinct from its own actual acquisition time. Study 1 release eligibility, timing and cell counts are not applicable to Study 2 reporting. The first formal Cycle began on Day 0; additional formal cycles follow the independent event/review rule.

Derive operational Day N from the [shared Pacific reporting calendar](../README.md#shared-daily-workspace-calendar) (formal research observation start for both studies: Pacific Day 0 = 2026-11-23); no daily owner reassignment is required. Maintain that day's substantive README, derived summary.json and evidence/README.md for the actual gate and any independent cycles, without duplicating canonical cycle evidence. Include actual acquisition windows, per-cycle endpoint/relationship and layer accounting, prior-cycle comparison, supplementary run identity deduplication and source references. A navigation-only README is not a completed daily research package. Follow the [common daily package presentation format](../../docs/record-path-conventions.md#daily-package-presentation-format-day-0-onward), including the daily_package envelope and full evidence inventory; a blocked day must explicitly retain its unknown attempt count and actual missing paths. A reporting day alone proves no work and cannot trigger a cycle. Report the actual Cycle or scoped trigger review on its own terms. A reporting day without a Cycle is not a blocked study. A documented gate, partial or failed collection, or an unresolved outcome remains valid research evidence within its actual class; attempt closure does not require all successes.

The approved VSHWK protocol allows a cycle to be initiated by either:

- a relevant public-infrastructure event; or
- a documented full-scope research review.

It does **not** prescribe a fixed daily interval, fixed maximum cycle count, predetermined wave count, or fixed calendar end date. Do not create a new cycle merely because the calendar advanced or a Day folder is expected.

1. Read fresh main, open PRs, the latest approved VSHWK Schema Response, the active immutable endpoint manifest, the current cycle ledger, and relevant source state. Retain the authority retrieval result; an unavailable revision census does not establish that no later approved revision exists. Review already retained same-day cycles and any separate gate before deciding the scope of another review.
2. Review only the trigger signals needed to decide whether a relevant public-infrastructure event has occurred. If a trigger check is made, preserve its exact source, locator, retrieval clock, and evidence separately. This minimal trigger surveillance is not a full cycle and is never retroactively counted as one of the 22 manifest endpoint attempts. If the same locator is queried again after a cycle's precollection intent is committed, preserve that later request as a distinct cycle attempt.
3. Record the reason a cycle is being considered. If neither a relevant event nor a documented full-scope review exists, record the daily gate as NO_CYCLE_INITIATED and do not execute the full 22-endpoint manifest.
4. Before the first full-cycle source request, create, commit and read back an immutable precollection intent containing the trigger/review reason, reporting-day label, actual declaration time, manifest version, authority ID, Project 490, and both lineage identities.
5. If a scope or endpoint change is needed, declare a new versioned manifest and rationale **before** collection. Never edit manifest v1 or silently add fallback endpoints. A transport-only change at the same exact manifest locator is separately declared in the intent before acquisition, including response-type and fidelity limits; it does not silently change endpoint identity, scope or scientific classification.
6. A reporting-day label uses America/Los_Angeles only. Preserve actual acquisition timestamps in UTC and Asia/Shanghai.

The daily gate disposition is workflow bookkeeping, not a new research-state taxonomy.

## 3. Fixed case, nested evidence, and endpoint denominator

- **One independent project-level case:** WorkflowHub Project 490
- **Lineage A:** welcome-to-github, WorkflowHub record 2332 v9, DOI 10.48546/workflowhub.workflow.2332.9
- **Lineage B:** zero-entropy-lab, WorkflowHub record 2334 v9, DOI 10.48546/workflowhub.workflow.2334.9
- **Analytical scope:** 8 predefined functional scholarly-infrastructure dimensions, not WorkflowHub platform levels or eight independent subjects
- **Per complete cycle:** 8 project-layer bundles and 16 nested lineage-layer evidence bundles
- The 16 nested bundles are repeated descriptive evidence within one case, **not 16 independent samples**
- **Manifest v1:** 22 endpoint locators across the eight layers; endpoint checks are collection granularity, not research sample size

| Layer | Manifest v1 endpoints |
|---|---:|
| L1 Source repository | 4 |
| L2 Workflow registry | 3 |
| L3 Archival repository | 2 |
| L4 Identifier registration / resolution | 4 |
| L5 Source preservation | 2 |
| L6 Testing, monitoring and execution | 2 |
| L7 Researcher attribution | 1 |
| L8 Discovery and aggregation | 4 |
| **Total** | **22** |

The v9 DOI/source commits listed in the [study case](README.md#current-approved-research-case) are historical anchors. Record subsequent source commits, workflow versions, registration states and genuine lifecycle runs separately; require an exact relation to the project or lineage, not merely a matching repository name. A repository archive or an author work entry does not automatically archive or identify the focal workflow. Fixed evidence may be cited with its original clocks and scope, never counted as a new retrieval.

Capture shared Project 490 (`shared`) and shared ORCID (`shared_candidate`) evidence once. Reference both scopes in both lineage analyses without duplicating the underlying source record. Check each nested bundle's endpoint IDs against manifest v1; a correct bundle count alone does not establish reference completeness. Keep the original summary pinned when correcting derived references.

## 4. Daily entry — copy only after the gate

### Daily review identity

- Operational Day N (calendar-derived):
- Reporting date:
- Reporting timezone (America/Los_Angeles):
- Reviewer:
- Daily review timestamp:
- Relevant public-infrastructure event or documented full-scope review:
- Evidence supporting the initiation reason:
- Cycle initiated: YES / NO
- If no cycle, reason:

### Precollection declaration — required before acquisition

- Cycle ID:
- Approved Schema Response ID:
- Manifest path and version:
- Precollection intent path:
- Precollection intent commit:
- Intent committed before first source request: YES / NO
- Declaration timestamp (UTC):
- Declaration timestamp (Asia/Shanghai):
- Reporting-day label (Pacific):
- No prior-day source state reused: YES / NO
- Planned bounded acquisition batches and checkpoint locations:
- Declared transport, any change from the comparator, and source-fidelity limits:
- Source authority freshness / unavailable revision-list evidence:

### Acquisition window and endpoint accounting

- Actual first source acquisition (UTC):
- Actual last source acquisition (UTC):
- Asia/Shanghai equivalent:
- Expected endpoints (from the declared manifest version; v1 = 22):
- Primary endpoint attempts:
- Explicit NOT_QUERIED rows and reasons:
- Explicit NOT_APPLICABLE rows and reasons:
- Follow-up attempts (kept separate from primary attempts):
- Original source-ledger paths and blob SHAs:
- Batch receipt commit(s), endpoint IDs and verified persistence:
- Interrupted batch/error and separately declared continuation, if applicable; unknown original attempts:
- Collector invocation clocks versus provider/extractor acquisition dates:
- Retained, unavailable or unknown attempt counts (keep distinct):
- Normalized endpoint outcome index:
- Cycle machine summary:
- Human-readable cycle report:

### Keep the evidence dimensions separate

1. **Endpoint retrieval:** RESPONSE_COMPLETE, RESPONSE_PARTIAL, NOT_FOUND_AT_QUERIED_ENDPOINT, RATE_LIMITED, ACCESS_BLOCKED, ENDPOINT_ERROR, NOT_QUERIED, NOT_APPLICABLE
2. **Relationship verification:** VERIFIED_DIRECT_LINK, RECORD_FOUND_LINK_UNVERIFIED, UNRESOLVED, CONFLICT, NOT_ASSESSED, NOT_APPLICABLE
3. **Record-condition flags:** STALE_METADATA, DUPLICATE_REPRESENTATION, CONFLICTING_METADATA; if the source does not serialize flags, record NOT_SERIALIZED / NOT_ASSESSED, not zero
4. **Testing / monitoring / execution:** retain exact workflow identity, run ID, attempt, triggering event, source revision, status, conclusion, and artifacts separately. Identify subsequent genuine lifecycle executions on their actual revisions; registered-v9 reproduction, later execution and registry testing/monitoring are distinct claims. Capture supplementary run evidence with its own provenance, not as primary endpoint recovery. A workflow definition or schedule declaration does not prove execution.

### Bounded disposition and next work

- Cycle disposition:
- Same-day and cumulative known canonical cycle accounting (exclude unknown historical gaps; distinguish replay from incremental arithmetic):
- Per-layer unresolved results:
- Lineage A unresolved results:
- Lineage B unresolved results:
- Source-fidelity limits:
- Deviations / corrections:
- Next-cycle priorities:

### Daily package closure (presentation only)

- Commit actual gate, diagnostic/cycle and evidence records first; use that source snapshot as `source_commit`.
- Fresh daily summary: `original_presentation: []`, `aligned_at_utc: null`; later reconciliation: actual alignment clock and pinned superseded presentation refs.
- Record the actual number of retained reviews, all source references, complete evidence inventory, and explicit clock limitations. Do not create a new source observation to fill a presentation field.
- Before daily presentation, verify each canonical cycle package and ledger entry; enumerate all associated cycle files and verify repeated inventory blobs and checkpoint reachability.
- Complete the [repository maintenance closure and preflight](../../docs/record-path-conventions.md#repository-maintenance-closure-and-preflight), including actual base/head entrypoint guard (or labeled equivalent), diff review, PR recovery and merged-main CI verification.
- Run `python -B tools/check_daily_packages.py`; report missing historical pins as partial custody verification, not PASS. The check is advisory and does not replace this study's gate or validator.

## 5. Collection and interpretation rules

- Account for every manifest locator with a primary attempt or explicit NOT_QUERIED / NOT_APPLICABLE reason.
- Preserve original errors and partial results. A complete attempt ledger is not a successful retrieval cycle.
- Use bounded batches sized to leave sufficient tool budget for evidence persistence; commit each receipt batch and verify its reachable blob before the next batch. Do not require one particular batch partition.
- Separate actual collector invocation start/end from provider event timestamps, extractor acquisition dates and cache freshness. A new request can return an older representation. Unknown freshness is not live evidence; an older extract alone is not proof of `STALE_METADATA` at the provider.
- Minimize retained public evidence to focal identifiers and relevant source fields. Exclude unrelated public-work entries, incidental personal information and secrets; label excerpting/redaction and preserve only necessary provenance. Distinguish expected-field completeness from raw HTTP-body custody.
- If orchestration or persistence fails, preserve the original intent, reachable receipts, error and known/unknown attempt accounting under the [capture-gap procedure](capture-gaps/README.md). Never infer missing receipts were not attempted or fabricate endpoint outcomes. A separately initiated review needs a new intent and actual clocks; no silent replay or backfill.
- At most one researcher-initiated retry for transient 5xx / timeout / rate-limit cases; respect visible Retry-After. If the intermediary hides the provider response, record opaque transport and do not claim retry compliance.
- Do not infer global absence from HTTP 404, empty extraction, 429, timeout, connector rejection, or access failure.
- Do not infer execution from a workflow file, registry record, or schedule.
- Do not silently substitute providers, fallback URLs, or endpoints outside the declared manifest.
- Keep primary attempts, supplementary follow-ups, raw source ledgers, normalized indexes, summaries, and interpretations separately traceable.
- Do not mutate OSF, WorkflowHub, Zenodo, DataCite, GitHub source repositories, Software Heritage, ORCID, OpenAIRE, or OpenAlex as part of a read-only cycle.
- A cycle may close with unresolved results; never optimize the report for an all-green disposition.

**Small and Stable · Contract before observation · Evidence before interpretation**
