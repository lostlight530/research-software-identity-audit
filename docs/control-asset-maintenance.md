# CONTROL asset maintenance / 控制仓公共资产维护

Both studies formally began research observation on Pacific Day 0 (2026-11-23). Original-dataset inclusion rules do not determine whether separate research activity was executed; actual evidence classes and inclusion rules remain distinct. See [shared chronology](../studies/README.md#independent-study-runtime-and-prospective-eligibility).

**Purpose:** current repository-level ownership and maintenance index, before any possible extraction or reuse. This is documentation of the existing CONTROL, not an independent study, a new framework, a migration plan, or a scientific contract.

**Scope:** both studies retain independent authority, runtime records and denominators. This guide identifies shared engineering and governance surfaces without moving study-specific files, copying evidence or changing the registered design. For scientific ownership use the [documentation map](README.md); for names and historical paths use [record path conventions](record-path-conventions.md).

## 1. Root governance and configuration

Each root file has a distinct responsibility. Links below are to the current owning files; the descriptions do not replace their rules.

| File | Responsibility | Maintenance boundary |
| --- | --- | --- |
| [README.md](../README.md) | Public orientation and two-study entry | Link to owners; do not promote monitoring or summaries into scientific authority |
| [OPEN_RESEARCH.md](../OPEN_RESEARCH.md) | Research-production and integrity guidance | Shared method guidance; study-specific rules remain with the respective authority |
| [RESEARCH_TEMPLATE.md](../RESEARCH_TEMPLATE.md) | Human-facing research record structure | Blank template, not an executed record or protocol |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Contribution classification, PR and validation process | A change to one surface does not authorize another |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Collaboration conduct and research integrity | Preserve observed, inferred and unknown distinctions; owner retains moderation authority |
| [SECURITY.md](../SECURITY.md) | Private vulnerability reporting and security boundaries | Do not expose credentials or unpatched vulnerabilities in public records |
| [DATA_HANDLING.md](../DATA_HANDLING.md) | Public-data minimization and privacy | Necessary canonical identifiers are not secrets; third-party material is not unrestricted |
| [AMENDMENTS.md](../AMENDMENTS.md) | Append-oriented substantive-change ledger | Actual entries require their own scope, authority and effective time; template text is not an amendment |
| [DEVIATIONS.md](../DEVIATIONS.md) | Append-oriented procedure-departure ledger | Preserve prior event and remediation; later success does not erase it |
| [RELEASE_POLICY.md](../RELEASE_POLICY.md) | Reviewed release and archival identity | Preserve tags, prior publication identities and dated addenda |
| [AUTHORS](../AUTHORS) | Authorship and maintainer attribution | Participation is not institutional endorsement or co-ownership |
| [LICENSE](../LICENSE) | Repository-owned material license | Does not relicense third-party evidence |
| [LICENSING.md](../LICENSING.md) | License scope and external material boundaries | Keep repository, external source and OSF object rights distinct |
| [CITATION.cff](../CITATION.cff) | Software citation metadata | Version pointers must reference established archive identity |
| [codemeta.json](../codemeta.json) | Software discovery metadata | Distinguish software family, version and current main |
| [.zenodo.json](../.zenodo.json) | Future archive metadata input | Review separately from docs-only changes; changing input does not update an existing deposit |
| [.editorconfig](../.editorconfig) | Editable text conventions | Do not normalize sealed source bytes |
| [.gitattributes](../.gitattributes) | Git checkout and retained-byte rules | Existing seals and intentional CRLF/LF handling must survive |
| [.gitignore](../.gitignore) | Local tooling byproducts | Do not hide research records or evidence |

## 2. Directory ownership

A shared directory name is not evidence that every file beneath it is generic. In particular, root-level Study 1 paths are not a shared scientific contract for Study 2.

| Directory | Actual owner or role | Maintenance disposition |
| --- | --- | --- |
| [`.github/`](../.github/) | Shared engineering: CI, issue and PR intake | Preserve independent study guards and report advisory outcomes separately |
| [`analysis/`](../analysis/README.md) | Study-bound descriptive/exploratory methods and scripts | Preserve method and cohort scope; do not generalize statistical rules |
| [`baseline/`](../baseline/README.md) | Study 1 canonical historical baseline | Frozen cutoff and retained original records; no cosmetic moves |
| [`contract/`](../contract/preregistration.md) | Study 1 root contract mapping | Protected; approved OSF response governs |
| [`corpus/`](../corpus/object-manifest.csv) | Study 1 fixed object manifest | Protected membership; CONTROL is not a sample |
| [`docs/`](README.md) | Shared current navigation and maintenance | Maintain role links; no new measurements in durable guidance |
| [`history/`](../history/README.md) | Historical diagnostics, evidence, documents and inventories | Preserve source bytes and attribution; no new acquisition here |
| [`observations/`](../observations/raw/README.md) | Study 1 reserved raw and derived prospective surfaces | Eligibility-gated; not a general record destination |
| [`provenance/`](../provenance/README.md) | Shared lineage policy; dated path map retained under history/migrations | Policy may be clarified; historical CSV remains a byte-preserved source artifact |
| [`schedule/`](../schedule/README.md) | Study 1 operational timing representation | No invented timepoints or retrospective schedule declarations |
| [`schema/`](../schema/counting-rules.md) | Study 1 machine-readable scientific constraints | Do not replace with generic rules or reuse as Study 2 schema |
| [`scholarly/`](../scholarly/README.md) | CONTROL publication and identifier governance; dated reviews archived | Distinguish current navigation from [dated source assertions](../history/documentation/scholarly-reviews/README.md) |
| [`studies/`](../studies/README.md) | Independent study workspaces | Protected from shared-asset cleanup; use the [shared calendar](../studies/README.md#shared-daily-workspace-calendar) and [record conventions](record-path-conventions.md) for substantive daily reports, machine summaries and evidence custody; no acquisition or scientific cycle by directory changes |
| [`templates/`](../templates/README.md) | Mixed record aids, including Study 1-specific envelopes | Reuse only within declared scope; no template is a result |
| [`tests/`](../tests/) | Shared engineering location for generic and study-specific regression tests | Test implementation behavior, not external scientific truth |
| [`tools/`](../tools/README.md) | Shared engineering location for generic helpers, study validators and dated verifiers | Use narrowest existing entrypoint; retain sealed historical verifier identities |

Low-frequency and historical records are intentionally maintained only by relevant evidence or contract events, not by the calendar. In particular, [Study 2 cycle corrections](../studies/osf-vshwk/cycles/corrections/) retain discrete dated reconciliation objects; [retrospective review](../studies/osf-vshwk/reviews/2026-12-03-day0-day9/README.md) retains the bounded replay of already captured evidence. The [archived tools](../tools/archive/) are navigated through the [tool lifecycle map](../tools/README.md#tool-lifecycle-map) and are not active acquisition entrypoints. [Raw](../observations/raw/README.md) and [derived](../observations/derived/README.md) prospective paths remain eligibility-gated, not incomplete directories to be filled. Keep original bytes and historical labels intact; append corrections when supported, without promoting old observations.

## 3. Maintain by change class

| Class | Typical owning surfaces | Review rule |
| --- | --- | --- |
| Navigation and prose | README, docs, shared guidance | Docs-only; follow [existing maintenance workflow](README.md#4-docs-only-maintenance-workflow) |
| Scientific scope or execution contract | Relevant study, contract, schema, schedule | Independent authority review; do not change through shared documentation |
| Evidence and correction | Owning dated record, provenance, correction ledger | Preserve original attribution, clocks and bytes; add a traceable correction |
| Engineering logic | tools, tests, CI, checkout/ignore configuration | Separate review of changed behavior, regression tests and actual validation |
| Publication metadata | CFF, CodeMeta, Zenodo input, scholarly identifiers | Separate metadata/release review; keep concept/version/archive identities distinct |
| Licenses or attribution | LICENSE, LICENSING, AUTHORS | Explicit rights/ownership review; no third-party relicensing by implication |

A review may involve several classes, but must state them explicitly. Do not classify a mixed metadata, executable or data change as docs-only. Existing [PR template](../.github/PULL_REQUEST_TEMPLATE.md) and [contribution policy](../CONTRIBUTING.md) remain the intake procedure.

## 4. Shared engineering and evidence boundaries

- Use the [tool lifecycle map](../tools/README.md) for the actual checker entrypoint; a shared location does not make a hard-coded study validator generic.
- Read the actual [CI workflow](../.github/workflows/validate.yml) and individual advisory outcomes. A successful workflow is not a scientific conclusion, new observation or proof that every possible check ran.
- Distinguish planned scope, attempted requests, retained results, source fidelity, derived calculations and interpretations. A repeated request is a new attempt, not recovery of missing original bytes.
- Record actual retrieval time independently of reporting date, source event time, derived execution time, Git commit time and archive time.
- Retain Git blob identities and artifact digests at their actual granularity. An archived source, selected public-field projection and live provider response are not interchangeable.
- Keep human-facing guidance, blank machine templates, executed records and historical evidence separate. No new unified runtime, generic schema or shared scientific denominator is defined here.

## 5. Current maintenance decisions

**File and documentation debt:** an existing file, document, directory assignment or dependency that violates its applicable repository conventions is a maintenance defect. Examples include unnecessary or duplicate documents, inconsistent presentation, missing owning-index links and incorrect references. Repair confirmed defects in their existing owning surfaces; do not create a separate debt register or duplicate evidence merely to describe a repair. Preserve historical records valid under their original conventions unless an explicit migration applies. Actual failed or partial acquisition, unresolved scientific results and unknown historical custody are not file debt by themselves; preserve their honest records and distinguish any separate defect in the files that carry them. Report the actual inspection scope rather than inferring repository-wide conformance from CI.

- **Protect by responsibility, not by freezing the whole repository.** Frozen contract authority, fixed corpus, baseline cutoff and historical source bytes remain protected; current navigation, metadata pointers, tools, templates and CI remain maintainable. Schedule and prospective observation changes require their own declared gate. See the [daily presentation format](record-path-conventions.md#daily-package-presentation-format-day-0-onward) and [tool lifecycle map](../tools/README.md).

- **Retain all existing top-level paths.** The archive consolidation already has a [migration ledger](../history/migrations/path-migration-2026-11-26.csv); a cleaner-looking tree is not grounds to move retained files.
- **Clarify scope of shared prose.** Root-level references to fixed objects, numerical denominators, baseline cutoff and registered schedule refer to Study 1; Study 2 follows its own approved contract and cycle rules. Neither is changed by this guide.
- **Separate publication metadata review.** At the pinned pre-maintenance inspection below, CFF and CodeMeta described two studies while Zenodo input described Study 1. Subsequent separately classified metadata maintenance aligned the future input with both documented pairs; see [release metadata policy](../RELEASE_POLICY.md#metadata-sources). The November 15 pointer and its [November 26 archive identity reconciliation](../RELEASE_POLICY.md#2026-11-26--sixth-control-release-identity-reconciliation-day-3) are historical. For current version/date pointers consult [CFF](../CITATION.cff) and [CodeMeta](../codemeta.json); for exact-version DOI identity and its dated verification scope consult the [canonical identifier index](../scholarly/README.md#canonical-identifiers) and [citation table](../scholarly/CITATION.md#exact-archived-software-versions). The metadata input and live-main pointers are not proof of deposited bytes or that later commits are included in an archive. No earlier release tag, archived byte or provider record is changed.
- **Preserve known tool coupling.** Study-specific path guards, historical replay checkers and provider adapters require independent review before any later extraction. No tool movement or generalization is part of this documentation work.
- **Do not equate documentation completeness with runtime coverage.** Existing checks cover their declared surfaces; this index is not a new checker and does not imply every possible record type is covered.

## 6. Inspection basis and limits

The pre-maintenance inspection is pinned to [main b1ca1b5](https://github.com/lostlight530/research-software-identity-audit/tree/b1ca1b5f89ab84177ad01811ddb8170b9b512c48), Git tree `91544e5b96872ce364d06da8bbcd5b77dec22ba1`: 16 top-level directories, 19 top-level files and 1,358 tracked blob paths in the returned non-truncated recursive tree. This is a dated inventory of Git paths, not a count of independent records, studies, observations, or unique source bytes. It excludes this maintenance change. Root policies and directory entrypoints were inspected; not every historical file body or external source was revalidated. No study day, cycle, release or prospective observation is created.


### Current navigation consolidation — 2026-12-01

The current README, documentation map, two study indexes and cycle ledger are consolidated around their owning evidence/contract links. Superseded transition prose is retained at the [pre-cleanup main revision](https://github.com/lostlight530/research-software-identity-audit/tree/ac62fa87d74a8021ddef770a959e84473d5fdd07), not copied into new intermediate Markdown files. Preserve historical reconciliation ledgers, source artifacts, deviations and failed captures; delete a tracked file only when its lack of current or evidentiary role and its dependency/locator disposition are established. No historical evidence or scientific state is changed by this presentation cleanup.


### Pacific Day 29 maintenance inspection — 2026-12-22

The fresh pinned [main tree](https://github.com/lostlight530/research-software-identity-audit/tree/1c305a02d11855fc62b892caf6c05ea727ebabcd) contains 16 directories, 19 root files and 2,167 tracked blob paths. The exact-blob grouping found 24 identical-byte groups covering 50 paths; all occur in historical diagnostics, evidence or inventory scopes. Their separate event ownership or retained paired presentation is not an established deletion candidate. The current [Day 29 record](../studies/osf-wa5v8/day29/README.md) and [independent Cycle](../studies/osf-vshwk/day29/README.md) update the owning navigation, authority pointer and cumulative ledger. Scope-bounded path/entrypoint, text/local target, historical classification and custody checks found no additional confirmed file-debt repair; do not infer all external links, YAML semantics, historical scientific findings or fragment targets were revalidated. The original Day 29 checkpoints and all frozen baseline, contract, corpus, schema, schedule, history and published archive bytes remain unchanged.

### Same-Pacific-day repeat maintenance inspection — 2026-12-23 UTC

Pinned main [50f06a7](https://github.com/lostlight530/research-software-identity-audit/tree/50f06a7a4a30ebadb68c949a18d531a06b0e122d) has 2200 tracked paths and 24 exact-byte duplicate groups (50 paths). The scoped offline baseline checks passed; duplicate byte identity alone does not establish obsolete ownership. The [Cycle index](../studies/osf-vshwk/cycles/README.md#cycle-index) omitted existing Day 28 and first Day 29 records from its table despite having dated narrative entries; restored these two navigation rows from canonical records and added the new Cycle 02. The shared and study-local Day 29 entrypoints now distinguish the four Study 1 diagnostic/patrol scopes from the two Study 2 Cycles. Existing dated scientific evidence and archived bytes remain unchanged; exact source checkpoints and superseded presentations are pinned. No change to contracts, corpus, manifest, schedule, release, external platform or study denominator. No general completeness or external link claim.


### Year-end OSF alignment — 2026-12-26

See the [independent dual-study evolution and governance baseline](../studies/governance/osf-study-evolution-2026-12-26.md) for the eleven-repository maintenance readback and both registration histories. The owner-supplied Overview texts are compared with retained authority, not substituted for it. The annual documentation alignment is distinct from scientific closure; no historical source, registered condition, schema, release or manifest is modified.
