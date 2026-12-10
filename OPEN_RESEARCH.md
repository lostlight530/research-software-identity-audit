# Open Research / 开放科研

**Formal research observation start / 正式研究观察启动：Pacific Day 0 — 2026-11-23 (America/Los_Angeles).** Both independent studies formally began observation on this reporting day and remain active. Study 1 began diagnostic observations; Study 2 began its first formal prospective Cycle. The preregistered prospective path is the intended best-case methodological alignment, not a prerequisite for conducting formal research or observations. Eligibility governs inclusion in the original prospective dataset only. Actual diagnostic, partial, failed and unresolved observations remain research records within their evidenced classes; do not retrospectively promote them or invent a schedule. See [study chronology](studies/README.md#independent-study-runtime-and-prospective-eligibility).

Status: durable open-research production guide  
Scope: shared research-production guidance for both independently governed studies, evidence, provenance, correction, release, and scholarly-metadata boundaries

This guide does not merge the two scientific contracts. The fixed corpus, layer counts, baseline cutoff and scheduled-point rules below belong to Study 1; Study 2 follows its [independent approved contract](studies/osf-vshwk/contract/README.md). Shared engineering ownership is described in the [CONTROL asset maintenance index](docs/control-asset-maintenance.md).

## Language policy / 语言政策

English is the canonical/default language of this contract. Chinese text may be
used for accessibility and interpretation. Repository evidence and the frozen
OSF registration remain authoritative over prose summaries.

英文为本开放科研契约的默认规范语言；中文可用于辅助理解；仓库证据与冻结的 OSF
注册始终高于解释性文字；

## Authority

This repository does not replace either approved preregistration. Each study's approved authority governs its own scientific scope and execution.

```text
OSF registration
= frozen research contract

GitHub main
= live operational research runtime

evidence + provenance
= support for observations

analysis
= bounded derivation from retained observations

Zenodo
= immutable archival/citation snapshots
```

If repository implementation conflicts with the frozen preregistration, the
conflict must be recorded as an amendment/deviation issue rather than silently
rewriting the contract.

## Research object boundary

For Study 1, the fixed research corpus is exactly `RS01`–`RS10`.

`research-software-identity-audit` is research-control infrastructure. It is
not `RS11`.

The preregistered analytical design remains:

```text
10 objects × 6 infrastructure layers
= 60 object-layer units per scheduled timepoint
```

Operational evidence collection may query seven concrete platforms. OpenAIRE
and OpenAlex remain distinct platforms under the single preregistered
`discovery_graph` layer.

```text
70 possible object-platform checks
!=
70 preregistered analytical units
```

For Study 2, the independent frame is one WorkflowHub Project 490 case, two registered v9 lineages, eight project-layer bundles and sixteen nested lineage-layer evidence bundles per complete cycle. Manifest v1 has 22 endpoint locators, not independent samples. See the [Study 2 daily template](studies/osf-vshwk/daily-research-template.md). Broader infrastructure diagnostics, supplementary surfaces and institutional interactions remain separately scoped, outside both study denominators unless independently admitted by the owning contract.

## Research-production method

A substantive research unit should make recoverable, where applicable:

1. research question;
2. preregistered or explicitly exploratory status;
3. fixed object, version, platform, and time identity;
4. evidence/source basis;
5. procedure actually executed;
6. raw observation;
7. verification or counterexample check;
8. derived result where valid;
9. bounded interpretation;
10. uncertainty and retest condition.

Unknown, blocked, rate-limited, partial, degraded, failed, unresolved, and
no-conclusion states are legitimate outcomes.

Do not manufacture a complete state matrix merely for presentation quality.

## Baseline and prospective separation

For Study 1, the initial baseline cutoff is:

`2026-10-05T23:59:59+08:00` (`Asia/Shanghai`).

Retrospective baseline reconciliation may occur later, but the true retrieval
timestamp and reconstruction status must remain explicit.

```text
live endpoint != historical proof
baseline != prospective dataset
later success != earlier success
```

Both independent study runtimes are already active; see the [runtime and eligibility distinction](studies/README.md#independent-study-runtime-and-prospective-eligibility). Study 1 original prospective dataset enrollment follows its frozen contract and operational schedule; zero eligible cells does not imply an unstarted study. Study 2 uses its own event/review-initiated cycle contract. Neither shared guidance nor a daily folder creates an eligible observation. The preregistered path describes intended best-case methodological alignment, not permission to undertake independent research. Eligibility is an inclusion rule for the original prospective dataset, not a judgment that other research is invalid. Preserve actual evidence and disclose departures, failures and unknowns without inventing decisions or retroactively changing their class.

For Study 1, a full end-to-end review is the preferred operational path, not an evaluation standard for the study, researcher or agent, nor a condition of research validity. Preserve partial work and judge claims by their supporting evidence and scope; provider outcomes, prospective inclusion and internal human–agent follow-through are distinct. See the [Study 1 closure distinction](studies/osf-wa5v8/README.md#review-closure).

## Evidence discipline

Prefer the smallest evidence artifact that verifies the claim. Distinguish provider-origin response bytes from connector representations, dated extractor excerpts and minimized field projections. Retain the literal fields necessary to support a positive identity or relationship claim; a collector boolean without those fields is not independently replayable source evidence. Record the observed transport and actual response type before parsing. Distinguish provider outcomes from connector refusals, extractor errors, collector/parser failures and interrupted evidence custody; an opaque intermediary's status is not a verified origin status.

For each material observation preserve, where applicable:

- object ID;
- platform;
- infrastructure layer;
- retrieval timestamp;
- source locator;
- attempt status;
- observation state;
- failure reason;
- evidence reference;
- correction/provenance link.

Do not interpret HTTP `404`, an empty search result, `429`, timeout, or access
failure as global non-existence unless the platform's observable contract
supports that inference. Separate service existence, record discovery, verified relationship, actual execution and institutional acceptance; a public service page or open contribution does not establish adoption or endorsement. Missing receipts establish neither zero attempts nor provider absence.

Before applicable acquisition, commit and read back precollection intent, then retain and verify each bounded receipt batch before continuing. Preserve original checkpoint identities and declared continuation clocks; missing original attempts remain unknown. Follow the [repository maintenance closure](docs/record-path-conventions.md#repository-maintenance-closure-and-preflight) without treating file maintenance or CI as scientific acceptance.

## Public data and privacy

Both studies primarily use public research-software, workflow and scholarly metadata.

Canonical public identifiers needed for reproducibility may be retained.

Public accessibility does not justify indiscriminate collection. Follow
`DATA_HANDLING.md` and exclude credentials, cookies, session identifiers,
private or expiring share tokens, IP addresses, unrelated telemetry, private
messages, and incidental personal information.

## Analysis

The planned Study 1 analysis is descriptive; the methods below describe that registered scope, not a new method prescription for Study 2.

Appropriate operations include:

- direct counts and proportions;
- timestamp differences where comparable;
- propagation ordering;
- state transitions;
- cross-layer consistency/difference;
- failure, partial, unresolved, and rate-limit frequencies.

Do not silently add imputation, causal modeling, NHST, p-values, global
composite scores, or other inferential machinery outside the research plan.

## History and correction

Historical records are append-oriented.

A material correction should preserve:

```text
source evidence
→ raw observation
→ normalized/derived observation
→ analysis
→ interpretation
→ reported conclusion
```

When an error is found, record the prior value, corrected value, reason,
supporting evidence, timestamp, and affected outputs.

Do not rewrite point-in-time history merely to make later records look cleaner.

## Open-science file responsibilities

- `README.md` — public orientation and study entry points.
- `docs/README.md` — durable directory ownership/navigation and docs-only maintenance boundary; not a separate research contract.
- `OPEN_RESEARCH.md` — durable research-production method.
- `RESEARCH_TEMPLATE.md` — human-facing bounded research template.
- `templates/` — machine-oriented operational templates.
- `AUTHORS` — repository authorship/maintenance attribution.
- `LICENSE` and `LICENSING.md` — reuse terms and licensing boundary.
- `CITATION.cff`, `codemeta.json`, `.zenodo.json` — software/citation metadata.
- `CONTRIBUTING.md` — contribution workflow.
- `CODE_OF_CONDUCT.md` and `SECURITY.md` — collaboration/security governance.
- `RELEASE_POLICY.md` — release and archive semantics.
- `.github/ISSUE_TEMPLATE/**` and pull-request template — reviewable intake.
- `AMENDMENTS.md` and `DEVIATIONS.md` — explicit governance history.

These surfaces improve openness and reproducibility; they do not establish
scientific validity by themselves.

### Research-series data contract / 研究序列数据契约

**中文**：固定十对象与六基础设施层的原始观测必须按对象 ID、层、适格时间点、来源版本、取得时间、状态和失败原因回溯；`history/diagnostics/` 的诊断统计不可进入 `observations/` 的前瞻性分母；阶段展示的聚合数字只表示按所声明口径计算的结果，不能替代 raw evidence 或 frozen OSF 合同

**English**: Every eligible original observation is keyed by fixed object ID, infrastructure layer, eligible timepoint, source revision, acquisition time, outcome and failure cause. Monitoring diagnostics are not prospective denominator cells. Aggregated stage displays must declare their calculation and cannot supersede raw evidence or the frozen OSF contract

## Release and scholarly metadata

Before a new archival release, verify agreement across:

- repository title and description;
- software author metadata;
- ORCID;
- license;
- concept DOI versus version DOI;
- OSF related identifier;
- release tag and release date.

A DOI or downstream index entry proves publication/representation, not runtime
execution, scientific validation, adoption, or reproduction.

## Permanent boundaries

```text
model != agent system
contract != observation
source exists != claim is true
raw observation != interpretation
checker present != checker executed
checker pass != scientific truth
publication != validation
indexing != repository truth
current state != historical state
```

## 中文摘要

本仓是两项独立 OSF 研究共享的执行、证据、provenance 与分析运行层，不是第 11 个样本；
Study 1 固定十个对象、六个分析层；七个平台只是采集粒度；Study 2 按独立获批合同运行；历史 baseline 与 prospective
dataset 必须分离，失败、未知、429、部分验证与无结论均为合法研究结果；任何公开结论
都应尽可能追溯到原始证据与时间戳；
