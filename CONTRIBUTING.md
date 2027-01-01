# Contributing

Both independent studies have been active since Pacific Day 0 (2026-11-23). Use the applicable schedule and declaration for a Study 1 scheduled timepoint, and the event or review trigger and declaration for a Study 2 Cycle. Retain diagnostics and unresolved results under their actual evidence classes. See [shared chronology](studies/README.md#independent-study-runtime-and-prospective-eligibility).

Contributions are welcome when they improve the study runtime, evidence quality,
reproducibility, validation, documentation, metadata, or developer experience
without changing the frozen research contract by implication.

## Start from the owning surface

Before proposing a change, identify what owns it using the [CONTROL asset maintenance index](docs/control-asset-maintenance.md). The root scientific paths below belong to Study 1; Study 2 has its own contract, cycles and evidence under `studies/`.

- `studies/` — independent study workspaces; shared governance changes do not authorize study-record edits.

- `contract/` — local mapping and documentation of the frozen preregistration;
- `corpus/` — fixed RS01–RS10 sample manifest;
- `baseline/` — historical/initial baseline and reconciliation records;
- `schedule/` — operational observation scheduling;
- `schema/` — machine-readable research and platform contracts;
- `observations/` — raw and derived study observations;
- `history/diagnostics/` and `history/evidence/` — retained historical diagnostic/source packages; `provenance/` — active claim lineage and traceability;
- `analysis/` — bounded descriptive analysis;
- `scholarly/` — citation, archive, and identifier metadata;
- `templates/` — scoped research and governance record aids; use each study's independent daily template;
- `tools/`, `tests/` and `.github/` — deterministic validation, regression tests and repository automation.
- `docs/` and `README.md` — human navigation and documentation-maintenance guidance (see [documentation map](docs/README.md)).

A change in one surface does not automatically authorize changes in another. Changes to citation/archival metadata, executable behavior, Git checkout rules or rights/attribution are separately classified from docs-only maintenance.

### 根目录文档和科研数据的分界 / Root documentation versus research data

根目录 README、研究政策和引用说明可以维护，但 OSF 冻结预注册、RS01–RS10 固定样本、六层计数契约、原始观测、历史日志和 DOI 对应的归档字节不能因文档改版而被修改或重新归类；引用阶段统计时声明源文件、观察时间、样本／层级分母、版本与完整性状态

The root README, research policy and citation guidance can be maintained; the frozen OSF registration, RS01–RS10 corpus, six-layer contract, raw observations, historical logs and DOI-archived bytes must not be silently reclassified or changed as a consequence. Stage statistics need source path, observation time, denominator, version and completeness status

## Documentation-only contributions

For link/navigation improvements, prose clarification, maintainer guidance, and non-data documentation hygiene, use the [docs-only guide](docs/README.md#4-docs-only-maintenance-workflow).

- A docs-only change must **not** modify observation or counter data, raw evidence, archived packages, schema/contract files, the fixed corpus, an operational schedule, or executable validation/analysis logic.
- Do not move previously published baseline, monitoring, evidence, or provenance directories to make the repository tree visually tidier. Old evidence locators, Git paths and checksums are part of reproducibility.
- A dated observation or experimental result belongs in its dated owning record, not as an undated repository status or a rewritten source report.
- Check relative links against the branch tree, independently inspect the diff, and distinguish **actually executed** validation from planned/not-executed verification. Repair confirmed file/document debt in the owning existing surface; do not classify scientific failures or unknown custody as document debt.
- Advisory CI protects repository invariants but does not certify an external API observation or scholarly interpretation.

## Research boundaries

Preserve these separations:

```text
OSF frozen contract != GitHub operational implementation
10 research objects != this research-control repository
6 preregistered layers != 7 operational platforms
historical baseline != prospective dataset
live endpoint != historical proof
raw evidence != derived observation != interpretation
HTTP 404 != global absence
HTTP 429 != absence
checker pass != scientific truth
```

Do not introduce `RS11`. For Study 2, preserve one project case, two registered lineages, eight layers and the independently declared cycle/manifest accounting. Neither study's analytical denominator applies to broader infrastructure reviews.

Do not convert an unresolved, rate-limited, partial, failed, blocked, or
unqueried state into success merely to complete a matrix.

## Historical records and corrections

Historical records are append-oriented.

When a material error is found, prefer an explicit correction,
reconciliation, amendment, or deviation record that preserves:

- the prior assertion;
- the new evidence;
- the reason for change;
- the retrieval timestamp;
- the affected analysis or conclusion.

Do not silently rewrite point-in-time evidence.

## Public data and privacy

Follow `DATA_HANDLING.md`.

Canonical public identifiers such as DOI, ORCID, repository URL, release tag,
SWHID, OpenAlex Work ID, and public record timestamps may be retained when they
are necessary for reproducibility.

Do not commit secrets, private communications, private/expiring access tokens,
IP addresses, unrelated telemetry, or incidental personal information.

## Verification

Run the checks appropriate to the changed surface. For new or reconciled study packages, follow the [repository maintenance closure and preflight](docs/record-path-conventions.md#repository-maintenance-closure-and-preflight) before PR, including owning-index and inventory dependency closure, actual or explicitly bounded equivalent preflight, source-checkpoint reachability, failure recovery and post-merge CI verification.

The repository checker is currently advisory by default:

```bash
python tools/check.py --mode advisory
```

Use strict mode only when intentionally testing hard enforcement:

```bash
python tools/check.py --mode strict
```

Report what was actually executed. Do not describe an unrun check as passed.

For research verification, name the assessed claim, exact reviewed revision, the verifier's role and the applicable coverage or denominator. A separate review of public metadata is not an independent re-acquisition or archive-byte check. Do not infer a publication, completed observation, or scientific acceptance from a merge or an advisory check.

## Pull requests

Keep pull requests small and reviewable. State:

- the problem and bounded change;
- affected research surfaces;
- evidence or metadata impact;
- checks actually run;
- known limitations or unresolved evidence;
- historical or prospective impact;
- security/privacy impact;
- the smallest practical rollback.

## License and attribution

Repository-owned contributions are submitted under the current `LICENSE`.
Third-party evidence retains its own attribution and licensing.

See `LICENSING.md` for scope details.

## Repository infrastructure

See the [GitHub contribution and automation index](.github/INDEX.md) for the local template, workflow and maintenance boundaries. The repository-root README remains the public project entry point.
