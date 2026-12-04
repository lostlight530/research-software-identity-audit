# Study 2 — Longitudinal Audit of an Open Research Workflow Across Scholarly Infrastructures

## Project and registration identity

This is **Pair 2** in the [2026-11-26 OSF Project–Registration crosswalk](../osf-object-pairing-crosswalk-2026-11-26.md): one public Project and one distinct Study Registration, not two study units. **Daily research template:** [daily-research-template.md](daily-research-template.md), which separates minimal trigger surveillance from initiating a full 22-endpoint cycle.

- **Public Project:** [OSF AUHJF](https://osf.io/auhjf/overview) · Project DOI [10.17605/OSF.IO/AUHJF](https://doi.org/10.17605/OSF.IO/AUHJF) · DataCite Work type `Project` (DOI registered 2026-11-12 in the supplied Works listing)
- **Study Registration:** [OSF VSHWK](https://osf.io/vshwk/overview) · Registration DOI [10.17605/OSF.IO/VSHWK](https://doi.org/10.17605/OSF.IO/VSHWK) · DataCite Work type `Study Registration` (DOI registered 2026-11-12 in the supplied Works listing)
- AUHJF is an entry point only; the OSF overview states that it holds no data or files
- The owner-confirmed AUHJF Project Description is mirrored **verbatim** in [public-project-description.md](public-project-description.md)
- That preserved OSF Project Description snapshot retains its stated historical focal case (WorkflowHub 2347 v2) and three-wave wording. It is project-level text, **not** the current VSHWK protocol authority. The supplied DataCite Commons Work listing separately presents an AUHJF Project DOI description naming Project 490 and lineages 2332 v9 / 2334 v9 while retaining the three-wave phrase. The two descriptions are distinct source representations; their field-level relationship and synchronization time are unknown. Preserve the original OSF text and see the [dated pair/metadata crosswalk](../osf-object-pairing-crosswalk-2026-11-26.md).
- **Current protocol authority:** VSHWK approved amendment [Schema Response 6afdcc7108de91a0f0cefd6c](https://api.osf.io/v2/schema_responses/6afdcc7108de91a0f0cefd6c/), submitted 2026-11-18T18:58:20.050020Z, `reviews_state=approved`
- **Retained November 24 registration-page metadata update:** OSF API `date_modified=2026-11-24T12:00:17.626133Z` (2026-11-24 20:00:17.626 Asia/Shanghai); this descriptive metadata update does not replace or amend the approved Schema Response
- Original VSHWK response `6af56f49221ba1b47e9f7490` and its 2347 v2 framing remain registration history; the approved amendment governs current prospective collection
- The supplied DataCite Commons VSHWK Work description also retains the earlier three-wave phrase. DataCite Work descriptions and OSF registration-page descriptions are descriptive metadata, not Schema Responses; the approved response above controls the current protocol.

**Formal research observation start: Pacific Day 0 (2026-11-23); active with formal prospective cycle collection.** The independent runtime and first precollection intent were established before the first primary acquisition on Pacific Day 0; see the [source-linked chronology](../README.md#independent-study-runtime-and-prospective-eligibility) and [Cycle 01](cycles/cycle-2026-11-23-pst-01/README.md). Later daily indexing or historical archive consolidation does not restart the study. The [canonical cycle ledger](cycles/README.md) preserves each cycle and separate custody gap under the unchanged approved initiation rules. The planned cycle procedure represents intended methodological alignment, not research authorization. Partial, failed and unresolved retrievals remain real research outcomes; neither a closed attempt cycle nor active research requires all external responses to succeed.

First primary acquisition: `2026-11-24T07:07:37.297Z` to `2026-11-24T07:09:58.002Z` UTC, Nov 23 Pacific / Nov 24 Asia/Shanghai. See [Day 0](day0/README.md). The planned prospective procedure is best-case methodological alignment, not a prerequisite for conducting research. Later reporting dates do not restart the program or initiate cycles by themselves.

## Current approved research case

The amended focal case is **one bounded WorkflowHub project**, [Project 490](https://workflowhub.org/projects/490), containing two paired embedded workflow lineages:

| Lineage | Source repository | WorkflowHub record | Registered version | DOI |
|---|---|---:|---:|---|
| A | [welcome-to-github](https://github.com/lostlight530/welcome-to-github) | [2332](https://workflowhub.org/workflows/2332?version=9) | v9 | [10.48546/workflowhub.workflow.2332.9](https://doi.org/10.48546/workflowhub.workflow.2332.9) |
| B | [zero-entropy-lab](https://github.com/lostlight530/zero-entropy-lab) | [2334](https://workflowhub.org/workflows/2334?version=9) | v9 | [10.48546/workflowhub.workflow.2334.9](https://doi.org/10.48546/workflowhub.workflow.2334.9) |

Registered source commits are historical identity anchors:
- A: `1c71b0d983021fd8fbcf6cc8cd2ccbbe7d0d6d2a`
- B: `5b360ed531812107cdd8fc1d26c808dcb393a4b8`

WorkflowHub 2347 v2 is historical context, not a current primary lineage. Historical record 2337 is not a third primary lineage and is contextual only where direct provenance supports it.

## Units and denominators

- Independent project-level case: **1**
- Predefined infrastructure layers: **8**
- Project-layer-cycle bundles: **1 × 8 = 8** per complete cycle
- Nested lineage-layer evidence bundles: **2 × 8 = 16** per complete cycle
- The 16 nested bundles are repeated descriptive evidence within one case, not 16 independent subjects
- Manifest v1 contains **22 endpoint locators**; this is collection granularity, not sample size

Shared Project 490 and ORCID candidate evidence are collected once and referenced at the appropriate analytical levels, not duplicated as independent records.

## Observation-cycle rules

The approved amendment specifies repeated observation cycles without a predetermined number of waves, fixed calendar interval, or fixed calendar end date. A cycle may be initiated by a relevant public-infrastructure event or a documented full-scope research review. Its reason must be recorded **before** collection begins.

A complete cycle accounts for every endpoint in its declared manifest by an actual attempt or an explicit, attributable reason for not querying it. A cycle may be complete by accounting while containing partial responses, errors, blocked endpoints, or unresolved relationships. Completion never means all providers succeeded.

For each cycle, preserve the actual precollection intent, manifest version, original source attempts, follow-up outcomes with their actual collection windows, normalized endpoint index, derived summary, project-level and nested lineage classifications, unresolved states, and bounded conclusion.

Actual source clocks are retained in UTC and Asia/Shanghai. America/Los_Angeles is a reporting-day label only; it never replaces the scientific acquisition timestamp.

## Repository custody and separation

This Study 2 namespace is inside the existing CONTROL repository. It is not a twelfth repository, RS11, or a third workflow lineage.

- Study 1 [5b329](https://osf.io/5b329/) retains its canonical root-level `contract/`, `corpus/`, `schema/`, and `schedule/`, plus established baseline, monitoring, evidence and conditional observation paths
- Study 2 VSHWK owns the separate `studies/osf-vshwk/` namespace: its `contract/`, `cycles/`, and calendar-derived daily reports and machine summaries
- VSHWK daily reports and derived summaries contain per-cycle outcome counts, prior-cycle comparisons, source references and supplementary evidence indexes; they do not copy canonical cycle evidence or turn a custody gap into a completed cycle
- [Capture-gap procedure and index](capture-gaps/README.md): preserve blocked execution/custody separately from validated cycles, without reclassifying the historical November 24 gap
- RS01–RS10, both focal source repositories, WorkflowHub and all external scholarly services are read-only research targets
- Only the existing CONTROL repository receives study-control documentation and retained evidence

## Daily workspace index

Use the [shared Pacific reporting calendar](../README.md#shared-daily-workspace-calendar) and [common presentation format](../../docs/record-path-conventions.md#daily-package-presentation-format-day-0-onward); Day labels are operational navigation, not cycle triggers. Canonical acquisition/evidence stays under `cycles/`.

| Day | Pacific reporting date | Report / machine summary | Recorded scope |
| --- | --- | --- | --- |
| 0 | 2026-11-23 | [Report](day0/README.md) · [Summary](day0/summary.json) | Cycle 01 (4 complete / 9 partial / 9 errors) |
| 1 | 2026-11-24 | [Report](day1/README.md) · [Summary](day1/summary.json) | Historical custody gap; attempts unknown; no validated cycle |
| 2 | 2026-11-25 | [Report](day2/README.md) · [Summary](day2/summary.json) | Independent cycle 01 |
| 3 | 2026-11-26 | [Report](day3/README.md) · [Summary](day3/summary.json) | Blocked capture attempt 01; separate cycles 02 and 03 |
| 4 | 2026-11-27 | [Report](day4/README.md) · [Summary](day4/summary.json) | Independent cycle 01 and supplementary evidence |
| 5 | 2026-11-28 | [Report](day5/README.md) · [Summary](day5/summary.json) | Two independent cycles 01 and 02 |
| 6 | 2026-11-29 | [Report](day6/README.md) · [Summary](day6/summary.json) | Cycle 01 and separate continuation gate |
| 7 | 2026-11-30 | [Report](day7/README.md) · [Summary](day7/summary.json) | Three independent cycles 01–03 |
| 8 | 2026-12-01 | [Report](day8/README.md) · [Summary](day8/summary.json) | Independent cycle 01 |
| 9 | 2026-12-02 | [Report](day9/README.md) · [Summary](day9/summary.json) | Independent cycle 01; 22/22 attempts, unresolved results |
| 10 | 2026-12-03 | [Report](day10/README.md) · [Summary](day10/summary.json) | Supplementary execution context only; no verified original formal Cycle |
| 11 | 2026-12-04 | [Report](day11/README.md) · [Summary](day11/summary.json) | Independent cycle 01; 22/22 attempts, unresolved results |

The [Day 0–9 retained-record integrity review](reviews/2026-12-03-day0-day9/README.md) audits the existing daily/cycle evidence chain and documents the in-place derived-reference correction; it is not a new study, cycle or substitute daily workspace.

## Operational entrypoints

- [Contract and authority](contract/README.md), [eight-layer scope](contract/endpoint-scope-crosswalk.md), [immutable endpoint manifest v1](contract/endpoints-v1.json).
- [Canonical cycle ledger](cycles/README.md), [cycle template](cycles/record-template.md), [daily research template](daily-research-template.md), [capture-gap procedure](capture-gaps/README.md).
- [Historical calendar reconciliation](../operational-day-reconciliation-2026-12-01.json) and [path migration](../day-package-path-migration-2026-12-01.json) preserve original labels and canonical cycle identities. Day 1 remains a custody gap; Day 2 does not replace it. Supplementary attempts are not primary outcomes.

[Prior expanded navigation](https://github.com/lostlight530/research-software-identity-audit/blob/ac62fa87d74a8021ddef770a959e84473d5fdd07/studies/osf-vshwk/README.md) remains available at its source revision.
