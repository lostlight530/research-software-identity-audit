# Research Template / 科研记录模板

**Formal research observation start / 正式研究观察启动：Pacific Day 0 — 2026-11-23 (America/Los_Angeles).** Both independent studies formally began observation on this reporting day and remain active. Study 1 began diagnostic observations; Study 2 began its first formal prospective Cycle. The preregistered prospective path is the intended best-case methodological alignment, not a prerequisite for conducting formal research or observations. Eligibility governs inclusion in the original prospective dataset only. Actual diagnostic, partial, failed and unresolved observations remain research records within their evidenced classes; do not retrospectively promote them or invent a schedule. See [study chronology](studies/README.md#independent-study-runtime-and-prospective-eligibility).

Status: prospective human-facing research template  
Scope: new bounded research, reconciliation, special analysis, or exploratory records

Operational observation batches should use the machine-oriented templates under
`templates/`. This file is for human-readable research records and does not
retrofit historical records. The relevant study's approved protocol and specific operational template always take precedence. This shared human-facing aid is not a universal scheduled-observation or cycle template.

## Record identity / 记录身份

- Research record ID:
- Owning study or CONTROL-only scope:
- Applicable authority / contract revision:
- Record type: diagnostic / eligibility gate / scheduled observation / independent cycle / broader infrastructure review / reconciliation / analysis / special / exploratory / non-execution
- Research status: preregistered / amendment-governed / exploratory / post hoc
- Logical date or period:
- Operational Day N (if in a daily study workspace; derive from the declared Pacific reporting date using the [shared calendar](studies/README.md#shared-daily-workspace-calendar), not scientific eligibility):
- Actual execution date:
- Retrieval/execution window:
- Base Git revision:
- Related schedule or cycle ID (where applicable):
- Precollection intent path / commit (if acquisition):
- Bounded checkpoint plan and retained receipt references:
- Related amendment/deviation IDs:
- Prior related record:

Use `UNKNOWN`, `NOT_APPLICABLE`, `NOT_EXECUTED`, or `NOT_OBSERVED`
instead of inferring a value from neighboring fields.

## Research question / 研究问题

State one bounded question that can be contradicted by evidence.

## Contract basis / 合同基础

- Frozen preregistration clause or repository contract:
- Declared object/case scope (fixed corpus where applicable):
- Infrastructure layer(s):
- Operational platform(s):
- Record class (prospective, baseline, diagnostic, or other declared class):
- Known limitations:

## Falsifiable hypothesis or bounded judgment / 可证伪假设

- Proposed explanation:
- Support condition:
- Falsifier:

If the record is purely descriptive and no hypothesis is appropriate, say so.

### Stage and publication linkage / 阶段与出版关联

- 中文：填写所属研究对象／case 与 infrastructure layer（适用时填写 RS 对象）、观测适格性、源修订与取得时间、原始／派生口径、缺失状态、OSF 预注册或软件 version DOI 的身份；不允许由 concept DOI 推断原始观察或实验执行
- English: Record the owning study's object/case and layer (RS object where applicable), eligibility, source revision and retrieval time, raw/derived denominator, missing state, and whether an identifier names the OSF preregistration or a software version DOI. A concept DOI cannot establish original observation or execution

## Evidence/source basis / 证据基础

For each material source record:

- source locator:
- publisher/platform:
- retrieval timestamp (actual UTC / Asia-Shanghai):
- response type, transport and source freshness:
- source identity/version:
- supported proposition:
- limitation:
- evidence reference (path / commit / blob or digest as applicable):

Do not count multiple URLs from the same evidence identity as independent
sources.

## Identity boundary / 身份边界

List identities that must remain separate in this record, for example:

- software family versus version;
- repository versus archive record;
- concept DOI versus version DOI;
- infrastructure layer versus concrete platform;
- release timestamp versus retrieval timestamp;
- historical event time versus current endpoint state.

## Procedure actually executed / 实际过程

Describe exactly what was queried, inspected, parsed, or calculated.

Do not describe an intended procedure as executed. Account for retained and unknown attempts separately, and distinguish provider failure, connector refusal, collector/parser error and capture custody failure. Use the [independent daily templates](templates/README.md#study-specific-daily-workflow-templates) for acquisition and the shared presentation format for closure.

## Raw observations / 原始观测

Record direct platform responses and retained evidence before interpretation.

```text
404 != global absence
429 != absence
empty result != non-existence
live endpoint != historical proof
partial != complete
```

## Verification and counterexample / 复核与反例

- Independent verification attempted:
- Verification role and assessed scope (same-producer readback, separate review or independent reproduction):
- Exact reviewed source or artifact revision and publicly inspectable receipt, when available:
- Counterexample/disconfirming check:
- Result:
- Unresolved verification gap:

If verification could not be performed, record why.

## Derived result / 派生结果

Only include calculations supported by comparable observed fields.

Appropriate examples:

- direct count;
- proportion;
- timestamp difference;
- propagation order;
- state transition;
- cross-layer difference;
- failure/partial/unresolved frequency.

No imputation or causal claim is implied.

## Interpretation / 解释

Separate:

- verified fact;
- raw observation;
- platform-returned state;
- evidence-based inference;
- hypothesis;
- unknown.

## Provisional conclusion / 暂时结论

Allowed outcomes include:

- OBSERVATION
- FINDING
- NO_CONCLUSION
- UNKNOWN
- PARTIAL
- DEGRADED
- REFUTED
- INVALIDATED

Do not manufacture a positive conclusion for cadence completeness.

## Correction and historical impact / 修正与历史影响

- Does this change a prior interpretation?
- Prior record/reference:
- Correction mechanism:
- Historical record preserved: yes/no
- Downstream analyses affected:

## Research increment / 研究增量

Record only what this unit actually added:

- new evidence;
- new state transition;
- new counterexample;
- narrower observable boundary;
- corrected interpretation;
- new uncertainty;
- NONE.

## Retest condition / 复验条件

State what future event, evidence, or platform state would justify retesting.

## Release/publication boundary

A repository merge, release, DOI, ORCID/OpenAIRE/OpenAlex appearance, or checker
pass is not itself evidence of the scientific conclusion.

When this record supports a public claim, include the traceable evidence path.
