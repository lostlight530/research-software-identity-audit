# Tools

The advisory daily-package checker verifies consistent presentation of both studies' formal observation start, Pacific Day 0 (2026-11-23). This is not a prospective eligibility test or evidence of a successful collection. The two studies retain distinct first-observation classes and acquisition clocks.

## Tool lifecycle map

Use the narrowest existing checker for the surface being reviewed. This index groups current files by lifecycle and does not introduce new workflow authority, execution, or study observations.

| Lifecycle / scope | Entry points | What the check can establish |
| --- | --- | --- |
| Study 1 contract and record semantics | [`check.py`](check.py) · [observation tests](../tests/test_observation_semantics.py) | Repository contract and prospective-record structure, not external platform truth |
| Study 1 operational custody | [`check_wa5v8_runtime.py`](check_wa5v8_runtime.py) | Relocated day-workspace paths and retained source identities; not a new acquisition |
| Study 2 approved protocol / cycles | [`check_vshwk_contract.py`](check_vshwk_contract.py) · [cycle contract tests](../tests/test_vshwk_contract.py) | Separate VSHWK manifest, cycle accounting and source/derived boundaries |
| Public artifact and path integrity | [`check_public_artifact_manifest.py`](check_public_artifact_manifest.py) · [`check_repository_text_integrity.py`](check_repository_text_integrity.py) · [`check_record_paths.py`](check_record_paths.py) | Byte digests, tracked-text syntax, links and path shape; not scientific validity |
| Retained historical diagnostics | [`check_retained_all.py`](check_retained_all.py) and dated `check_research_*` / `check_retained_*` scripts | Bounded source-specific rechecks, not a complete historical API replay |
| Daily package format and custody | [`check_daily_packages.py`](check_daily_packages.py) | Day 0 onward in both studies; formal Day 0 observation-start presentation, substantive entrypoints, nonblank files, JSON/JSONL parsing, naming, source inventories and blob references; advisory only |
| Newly added dated records | [`check_new_record_entrypoints.py`](check_new_record_entrypoints.py) | PR-only structural entrypoint guard, not a retroactive requirement for old packages |
| Public source diagnostic / projection | [`public_source_recheck.py`](public_source_recheck.py) · [`public_source_transport.py`](public_source_transport.py) · [`public_source_semantics.py`](public_source_semantics.py) | Bounded explicit diagnostics, not automatic enrollment in prospective data |
| Exploratory analysis | [Analysis guidance](../analysis/README.md) · [Zenodo benchmark workflow](../.github/workflows/exploratory-zenodo-benchmark.yml) | Labeled exploratory comparisons, not preregistered primary inference |

**CI entrypoint:** [`validate.yml`](../.github/workflows/validate.yml) distinguishes blocking structural checks from advisory results and publishes individual outcomes. A green job cannot certify external evidence or scholarly interpretations. See [contribution rules](../CONTRIBUTING.md) before tightening enforcement.

## Daily package format and custody (2026-12-01)

Run `python -B tools/check_daily_packages.py` for the common daily-package presentation contract documented in [record path conventions](../docs/record-path-conventions.md#daily-package-presentation-format-day-0-onward). It reads local files, checks naming and nonempty content, parses JSON/JSONL, checks report sections, summary fields, identity/calendar, formal Day 0 observation-start metadata, evidence links and blob references. Missing historical pinned commits are explicitly reported as PARTIAL_UNAVAILABLE_PIN, with a nonzero advisory exit. CI fetches full reachable history for exact commit:path verification. The checker recursively validates all explicitly structured path/blob references in each complete daily summary (including nested and repeated references) and reports verified-current, verified-pinned, unavailable-pin and error counts separately. Day 0's original cycle uses an explicit legacy field mapping; canonical bytes remain unchanged. It also checks daily Study 2 cycle enumeration, complete canonical cycle file inventory and equality of selected derived counts/classifications/windows with the owning cycle summary. Synthetic offline regression tests run in the same advisory step. Fresh reports use an empty original_presentation list and null alignment clock; later reconciliations retain actual alignment clocks and pinned superseded presentations. It retains unknown Day 1 attempts and scientific boundaries; it does not independently adjudicate eligibility, verify scientific validity or access providers. The [CI workflow](../.github/workflows/validate.yml) runs it as a separate advisory step and publishes its actual outcome.

### Read the custody outcome

The `source_reference_status_counts` keys distinguish exact current file bytes (`VERIFIED_CURRENT`), an exact retained commit:path Git blob (`VERIFIED_PINNED`), an unavailable commit object (`UNAVAILABLE_PIN`) and malformed, missing or mismatched evidence (`ERROR`). The recursive reference walk counts occurrences, including repeated references; it is not a count of distinct evidence objects. Study 2's daily canonical-cycle projection requires a verified **current** summary and inventory of all files in that cycle directory.

Use `custody_validation_status` and the exit code together: `PASS` returns 0; `FAILED` (errors) or `PARTIAL_UNAVAILABLE_PIN` (unavailable historical pins without errors) returns nonzero. An unavailable pin is not a proven mismatch, and the JSON always reports `scientific_validity_verified: false`. See [source-reference and projection regressions](../tests/test_daily_packages.py).

## Study 2 — OSF VSHWK contract and cycle validation

Run `python -B tools/check_vshwk_contract.py` to validate the independent Study 2 namespace offline. It checks the approved-response and Project 490 identity anchors, immutable endpoint manifest, cycle accounting, retrieval and relationship-state denominators, UTC / Asia-Shanghai / Pacific reporting-day consistency, source-ledger Git blob identities, and source-versus-derived evidence separation. It makes no network requests and does not modify records.

Synthetic regression tests:

```bash
python -B -m unittest discover -s tests -p "test_vshwk_contract.py" -v
```

This validator is separate from the Study 1 RS01–RS10 checker. It does not query providers or convert endpoint errors into evidence of absence. Its structural `PASS` and exit code 0 can coexist with `VSHWK CUSTODY: DEGRADED` and an `incomplete_custody` list: the retained Day 1 cycle `cycle-2026-11-24-pst-01` has unknown endpoint-row count and is not counted as a validated cycle. Contract failure returns 1. Read both dispositions; exit 0 does not establish complete historical custody or scientific acceptance.


## Read-only retained-evidence verification

Run `python tools/check_retained_all.py` to verify the retained October 14–15 diagnostic packages without rewriting their `offline-verification.json` files. The command calls the existing verification functions, prints an aggregate summary and returns a nonzero exit code if any check fails. It makes no network requests and does not create a new observation.

Run `python tools/check.py --mode strict` separately for the research contract. The aggregate command is limited to its listed retained packages; it does not claim verification of every historical package or a live institutional state. The targeted `.gitattributes` rules preserve their sealed LF bytes on Windows checkout. Both the aggregate retained-evidence replay and strict contract checker now run as separate advisory steps in the current CI; the earlier local-only statement described their original introduction.

This directory contains small validators, collectors, normalizers, and analysis helpers that implement the repository's explicit contracts.

Tooling must not silently change research semantics.

## Contract checker

Run:

```bash
# bootstrap/default: report findings without blocking work
python tools/check.py --mode advisory

# explicit enforcement when you intentionally want a hard gate
python tools/check.py --mode strict
```

The checker is dependency-free and currently verifies:

- the corpus remains exactly `RS01`–`RS10`;
- corpus repository identities remain unique and fixed;
- the preregistered infrastructure taxonomy remains exactly six layers;
- the operational platform vocabulary remains seven explicitly mapped platforms;
- OpenAIRE and OpenAlex remain distinct platforms under `discovery_graph`;
- the preregistered denominator remains 60 object-layer units;
- observation records require a concrete platform and evidence references;
- failed observations require a failure reason;
- no observation can introduce `RS11`;
- the initial baseline preserves its cutoff, reconciliation timestamp, Codex provenance, Zenodo counters, and Software Heritage `NOT_VERIFIED` boundary;
- live Zenodo counters cannot be backdated;
- the public-data handling policy retains its key exclusions.

GitHub Actions runs both modes on pull requests and pushes to `main`: the advisory invocation reports findings, and the separate **strict contract validation** step is also advisory at the workflow level (`continue-on-error: true`). Strict mode returns a nonzero code for contract failures and can be used locally as an explicit hard gate. A successful job does not establish the strict step succeeded; inspect its original outcome in the published advisory summary.

## Observation semantic preflight (2026-10-25)

The existing `check.py` now checks **all seven platform-to-layer pairs**, offset-aware observation/release clocks, impossible failed/full-verification combinations, example-only evidence references, and the structural prerequisite for active-schedule raw prospective records. It does **not** establish eligible release history or scientific validity. The new tests use temporary **synthetic-only** fixtures:

```bash
python -m unittest discover -s tests -p "test_observation_semantics.py" -v
```

CI runs these tests with an explicitly **advisory** step (`continue-on-error`). For source/agent responsibility, transport-versus-observation states, non-comparable counters, exception handling and **human acceptance** boundaries, see [observation assurance review](../history/documentation/method-and-integrity-reviews/observation-assurance-2026-10-25.md). OSF, schema, baseline, schedule, and retained evidence are unchanged.

## Raw versus derived validation (2026-10-25)

The checker validates prospective raw JSON observation attempts with platform/layer/timepoint/retrieval contracts. Derived JSON is **not another platform observation**: it receives a separate, minimal lineage preflight requiring an attributable method, execution clock, and existing raw input file references. This protects the source → raw → derivation boundary without fabricating a new 60-cell timepoint. See [derived record guidance](../observations/derived/README.md#operational-json-lineage-preflight-2026-10-25). The tests use synthetic files only; source data and OSF remain unchanged.

## Public artifact digest verification (2026-10-25)

Run `python -B tools/check_public_artifact_manifest.py` to verify the 15 manifest-listed **published** October 25 field-projection/monitoring artifacts against their declared byte lengths and SHA-256 hashes. Pass `--manifest PATH` to verify any compatible repository-relative manifest; both historical `artifacts` and newer `files` keys are recognized. The verifier rejects duplicate/self-referential/out-of-repository paths and reads evidence as **bytes without executing it**.

The manifest check is a **published-object integrity** check, **not** authentication or reproduction of the local-only original HTTP response bytes. It does not claim external platform correctness, semantic truth, original transport availability, or a newly scheduled observation. The synthetic tamper/missing/duplicate tests live in `tests/test_public_artifact_manifest.py`; both verifier and tests run in advisory CI. No historical evidence is rewritten.


## All-manifest integrity coverage reconciliation (2026-10-26)

The previous default command checked the October 25 artifact manifest only, so the new October 26 manifests were **not in the configured CI checksum step**, even though the rest of CI could be green. This was an assurance-coverage gap, not evidence that the October 26 artifacts were invalid or that third-party platform claims were correct.

Run `python -B tools/check_public_artifact_manifest.py --all` to discover every `history/evidence/**/artifact-manifest.json` on the checked-out branch and verify **all** declared published files. Output lists each manifest, row count and failures; a newly added manifest is automatically included, and no discovered manifests is an explicit failure. `--manifest PATH` and the historical no-argument default remain supported for targeted checks. The all-manifest step is still **advisory** in CI, consistent with bootstrap validation policy. Read the actual step log, not only the workflow conclusion.

This verifier is offline and read-only. It does **not** assert historical raw HTTP bytes were independently replayed, nor does it validate platform authenticity, data interpretation, scientific conclusions or prospective eligibility. See the [dated coverage reconciliation](../history/documentation/method-and-integrity-reviews/public-manifest-coverage-reconciliation-2026-10-26.md).


## General tooling responsibilities

Tools should:

- validate object IDs against the fixed manifest;
- validate infrastructure-layer and operational-platform IDs;
- validate observation records against the repository contract;
- check required provenance;
- preserve failed attempts;
- reject undeclared sample-object expansion;
- keep operational schedule labels traceable;
- distinguish warnings from evidence-backed conclusions.

No external API credentials, cookies, session data, or secrets belong in the repository.

## October 10 Zenodo version extract

The 32-row independent [version-counters-independent.csv](../history/diagnostics/2026-10-10/02-reconciliation/version-counters-independent.csv) is a **derived** public-field extract reviewed against Zenodo search, `/versions`, and individual-version endpoints. It is **not** a preserved 32-response raw HTTP transport archive, and its batch windows are not per-request server times.

Its contract is specified in [schema/counting-rules.md](../schema/counting-rules.md#supplementary-zenodo-version-family-reconciliation-2026-10-10). Any locally executed replay/checker must retain per-family identifier joins and flag attached aggregate disagreements instead of fabricating missing counts. **Historical introduction boundary:** this note did not itself add a checker to Actions. The current workflow includes the separate configured retained-evidence advisory steps listed above.

## October 14 retained diagnostics

Run `python tools/check_retained_reconciliation_20261014.py` locally to verify the three October 14 packages, canonical IDs, hashes, source fields, DOI route convergence, counters and source separation. It makes no network calls. Current CI invokes its verification function through the advisory `check_retained_all.py` aggregate.

## Evening new-release verification

Run `python tools/check_retained_evening_20261014.py` locally for the new release/DOI/version/page joins. It makes no network requests. Current CI invokes its verification function through the advisory `check_retained_all.py` aggregate.

## October 15 morning retained evidence

Run `python tools/check_retained_morning_20261015.py` locally for the new source, aggregation, version-count and identity joins. The checker is offline; current CI invokes its verification function through the advisory `check_retained_all.py` aggregate.

## October 18 research capture

Run `python -B tools/archive/check_research_capture_20261018.py` for read-only public-artifact hashes, field joins and count consistency. Original raw response/ZIP bytes are locally retained and not included in this public field-extract package. Current CI runs this path-aware checker as a separate advisory step.

## October 20 research recheck

`python -B tools/archive/check_research_recheck_20261020.py` verifies the new diagnostic package offline without writes or network. Current CI runs this path-aware checker as a separate advisory step.

## Read-only Zenodo family/URL-shape replay (2026-10-24)

Run `python -B tools/check_zenodo_family_rollup.py` (or pass `--directory PATH` for an equivalent retained package). It cross-checks 12 family identities, per-family version DOI rows, and normal/diagnostic URL statistics using Python's standard library, with **no network call**. The historically observed 2,681 versus 2,836 source-field difference is kept as `UNRESOLVED_TWO_URL_REPRESENTATIONS`, **not failed arithmetic, proven visit growth, or an uncached-origin claim**. The GitHub Actions step is explicitly advisory. See [the diagnostic-only replay note](../history/diagnostics/2026-10-24/03-offline-family-stat-replay/README.md).

## October 24 local-history handoff byte and object check

Run `python -B tools/check_local_handoff_20261024.py` for a local **offline and read-only** consistency check of the separately attributed retrospective [handoff package](../history/diagnostics/2026-10-24/04-local-history-evidence-handoff/README.md). It checks all 28 manifest-listed file bytes/SHA-256 (the manifest excludes itself), exact projection fields/allowed present source URLs and preserves 21 null public URL locators without guessing their sources, frozen RS01–RS10 mapping, content-addressed tar member SHA-256, ledger count, and non-prospective classification. CI runs the checker in an explicitly **advisory** step; inspect the step outcome rather than treating overall green CI as proof it passed. It does not reconstruct original HTTP transport, verify third-party claims, prove source freshness, or generate research observations. The [bounded post-handoff check](../history/diagnostics/2026-10-24/05-post-handoff-integrity-recheck/README.md) records the independent same-day GitHub Releases read and separate evidence scopes.

## Historical diagnostic/evidence archive path and ownership check (2026-10-24)

Run `python -B tools/check_record_paths.py` to validate the documented [record-path conventions](../docs/record-path-conventions.md) **without renaming original records**. It checks event-directory date/ordinal/kebab envelopes, every human entrypoint, exactly one YAML/JSON machine record for monitoring events except the declared offline-only replay, date-local sequential numbering, full monitoring-index coverage, and matching event identity for separately stored evidence companions. It also validates the new additive legacy README links. CI runs it as an **advisory** step; read the step result, not merely the workflow's green status. This does not query scholarly services, verify source authenticity, or produce a prospective observation. See [the dated classification review](../history/documentation/method-and-integrity-reviews/record-path-classification-review-2026-10-24.md).


## Bounded diagnostic monitoring projection consistency (2026-10-27)

The existing read-only `tools/check_record_paths.py` also checks a **self-declared**
`source_attempt_rows` in a dated JSON monitoring record against its adjacent
`source-attempts.csv`, when that field is present. It checks row count, duplicate
attempt IDs, required fields, timezone-aware batch clocks and membership of
row batch windows in the declared record envelope. Earlier event formats
without this field are not migrated or reclassified. Synthetic negative tests:

```bash
python -m unittest discover -s tests -p "test_monitoring_projection.py" -v
python -B tools/check_record_paths.py
```

This is `LOCAL_PROJECTION_CONSISTENCY` only. A batch window is **not** an
individual HTTP request timestamp. This validator neither authenticates third-party
response bytes nor proves freshness, completeness, the correctness of numeric
claims, OSF prospective eligibility, or independent reproducibility. Keep the
CI step advisory while schemas and evidence representation mature.

## November 5 bounded 34-surface monitoring ledger consistency preflight

The existing read-only `python -B tools/check_record_paths.py` now additionally validates the **November 4–5** `bounded_diagnostic_source_access_not_prospective` summary and `surface-access-recheck.csv` pairs: exact surface IDs, row and status counts, retained failure IDs, extractor receipt identities, UTC-day acquisition label precision, and when supplied, client-batch clock/receipt agreement. Two historical machine-summary layouts are supported without rewriting either. Synthetic-only negative/positive cases are included in `tests/test_monitoring_projection.py`, already invoked by advisory GitHub Actions. This guard checks **retained record structure**, not provider-byte provenance, external freshness, adoption or OSF prospective eligibility. Its source and dated full-repository rationale are documented in [November 5 file maintenance audit](../history/documentation/inventory-ledgers/research-control-first-day-to-2026-11-05-file-maintenance.md). No new dependency or strict CI gate is introduced.


## Repository-wide tracked text integrity preflight (2026-11-10)

Run `python -B tools/check_repository_text_integrity.py` to perform a read-only, dependency-free scan of every Git-tracked text file in the checkout. It checks UTF-8 decoding, JSON syntax, CSV row-width consistency, and repository-relative Markdown inline/reference/HTML links. The checker skips binary/non-text files, makes no network requests, and modifies no files. It does **not** parse YAML semantics, validate Markdown fragment anchors, fetch external links, or establish scientific validity. The workflow runs it in **advisory** mode; its synthetic parser tests are separate and do not replace source-record checks.

## Future bounded public-source transport, November 17 remediation

The dated `history/diagnostics/2026-11-13/01-full-institutional-recheck/collector.py` and
the November 15/17 archived ledgers are **historical sources** and are not edited
to pretend that their previously recorded EDAM truncation did not occur.

For **new diagnostic captures**, use the standalone read-only collector:

```bash
# One fresh, bounded EDAM OWL attempt (not a successful-identity assertion)
python tools/public_source_recheck.py --output /tmp/public-edam-diagnostic --only-key '15:EDAM'

# Distinct source-key + scope selection; never treat one DOI as global coverage
python tools/public_source_recheck.py --output /tmp/public-openaire-diagnostic --only-scope openaire_doi --only-key '10.17605/osf.io/5b329'

# An explicit new attempt of all the same 458 known source keys
python tools/public_source_recheck.py --output /tmp/public-458-diagnostic

# No HTTP or archival mutation: synthetic tests and CLI parsing
python -m unittest discover -s tests -p "test_public_source_transport.py" -v
```

The new collector preserves the dated 34 supplementary URLs, the 102 known-DOI
cohort at three discovery services, 67 Zenodo version records, and the original
11 GitHub/RSD/10 SWH/WorkflowHub checks. The EDAM 3.4 MB ontology alone is
allowed **4 MiB**, and other successful responses retain the 2 MB bound.
Non-200, rate limits, 404s, timeout, byte limits and missing fields remain
explicit blocked/partial/unresolved results. A complete Zenodo fixed-version
sum requires all 60 valid counters; absent counts produce `null`, not zero.
The subsequent 2026-11-17 full 458-attempt diagnostic exposed **79
`TimeoutError` outcomes among 102 OpenAIRE DOI queries at a 7-second client
timeout**, not 79 proven DOI absences. For future captures, the
`api.openaire.eu` host alone now receives a **12-second per-request
socket timeout**, recorded on each attempt. There are no silent retries,
the 2-request per-host semaphore remains, and partial request outcomes
remain legitimate outcomes. This is a revised **instrument setting**:
comparisons with older 7-second attempts must disclose the difference.
The 102-DOI *full-cohort* positive count is `null` unless every requested
key has a successful parseable response, while a separate
`openaire_positive_among_successful_queries` is explicitly only a
partial-response subset count. OpenAlex canonical matches follow the
same all-keys rule; Zenodo fixed-version totals require all 60 records.

A successful public HTTP retrieval still does not prove identity, indexing,
fresh preservation, institutional use, or a human visit. No provider response
bodies, credentials, or restricted metadata are archived.

[The manually dispatchable public-source diagnostic workflow](../.github/workflows/public-source-diagnostics.yml)
makes **one EDAM request and one separate OpenAIRE DOI sample on collector-related PR changes** and can run
all 458 fixed keys **only when explicitly selected** in Actions. It stores
minimized request clocks, error/status, hash, public projections and provenance
in short-lived artifacts; nothing is silently promoted into a prospective
observation or historical baseline. Investigate the 403/404/dns failures
at their owning service rather than replacing them with invented success.

[The contract CI](../.github/workflows/validate.yml) still runs other checks
advisory during schema convergence. Its job summary now prints the original
`steps.<id>.outcome` for every advisory step and emits `ADVISORY_DEGRADED`
when any test fails, even when the GitHub workflow's overall status is green.
Treat a green badge as workflow completion, **not** blanket evidence of checks.

## Source-specific public surface semantic projection (future-only)

`tools/public_source_semantics.py` projects a bounded, complete fresh response for six
existing 34-surface diagnostic keys: bio.tools, OpenEBench tool metadata,
Handle URL mapping, Crossref DOI registration agency, CiteAs citation
metadata and EDAM OWL/RDF-XML. It is dependency-free, network-free, conservative
on exact identifiers, and never returns raw provider bodies or unrelated
contact fields. Importantly, a registry entry does not imply adoption, a
monitoring tool card does not imply benchmark execution, and Crossref's agency
lookup does not imply Crossref registered the DOI.

The existing `tools/public_source_recheck.py` uses these projections for
future **successful complete** requests. A 403/404/timeout/truncated request
remains blocked/unknown. Historical source-attempt ledgers and their SHA-256
manifests are unchanged. The original DOI and Zenodo denominators remain fixed.

Run offline regressions with:
```bash
python -m unittest discover -s tests -p 'test_public_source_semantics.py' -v
```

## Narrow pull-request guard for newly introduced dated record envelopes

`tools/check_new_record_entrypoints.py` prevents a repeat of the November 22
entrypoint omission: for a **new** `studies/osf-wa5v8/dayN/monitoring/YYYY-MM-DD/NN-event/` package it
checks `README.md`, exactly one `record.json` or `record.yaml`, and a
`studies/osf-wa5v8/dayN/monitoring/README.md` index reference. A **new**
`studies/osf-wa5v8/dayN/evidence/YYYY-MM-DD/NN-event/` companion must have `README.md` and a
matching monitoring event. Pre-existing event directories are intentionally
excluded from this narrow PR-only gate, so historical baseline repair and
scientific evidence consistency remain covered by the existing *advisory*
checkers, not silently converted into strict enforcement.

The GitHub Actions PR job compares tracked paths at the immutable PR base SHA
against the candidate checkout. The workflow now fetches full reachable Git
history (`fetch-depth: 0`) for historical custody checks and the exact base;
the entrypoint guard itself reads only the base tree and current tracked paths.
No API calls, provider fetches, schedule declarations, releases, or observations
are performed by the checker. The unit tests run on PR and main push; the new-event
structural check blocks only PRs that introduce an incomplete dated package.
It does not attest JSON/YAML scientific semantics, origin HTTP response
authenticity, or the prospective execution schedule.

Reproduce with Python 3.12 in a checkout where the base SHA is available:

```bash
python -B -m unittest discover -s tests -p 'test_new_record_entrypoints.py' -v
python -B tools/check_new_record_entrypoints.py --base <40-character-pr-base-commit-sha>
```

A green workflow remains insufficient evidence of successful *advisory*
checks: inspect the workflow's advisory outcome table and actual checker
results separately.


## Archive-aware historical verifier entrypoints

The original root-level `check_research_capture_20261018.py`, `check_research_recheck_20261020.py`, `check_retained_morning_evidence.py`, and `check_retained_facility_evidence.py` are retained byte-for-byte because their exact Git blobs are referenced by historical artifact manifests. They are source artifacts, not the current path-aware entrypoints.

Current offline replays for the October 18 and October 20 packages live under `tools/archive/`. They resolve legacy `evidence/` and `monitoring/` locators to `history/evidence/` and `history/diagnostics/` without rewriting the historical manifests.
