# Frozen research contract

## 中文专业对应与范围 / Chinese subject counterpart and scope

**实质研究对象 / Exact subject:** OSF 冻结研究方案覆盖 RS01–RS10、六层、每计划时点 60 个对象层单位，绝不把七平台 70 项检查替代原始设计

**English owning title:** Frozen research contract

**冻结保护 / Freeze guard:** 本段只是原有条款的非规范性语言指引，不构成对 OSF Registration 的写入、增补、修订或新计划时点 / This is a non-normative translation aid, not an amendment to the registered contract

**单位与版本 / Unit and version:** 读者需要同时确认 RS01–RS10、六层与七具体平台的不同口径，以及原始研究、版本化软件发行、实时外部平台数据的独立身份，任何未知保持未核实 / Keep distinct denominators, exact release identity, observation clocks, unknown source responses and the frozen preregistered boundary

| English original section / 原文章节 | 中文定位 / Chinese mapping |
| --- | --- |
| Frozen boundaries | 冻结的研究边界 |
| Evidence rule | 证据认定规则 |
| Schedule representation | 时间计划与真实执行 |
| Authority order | 权威先后关系 |
| Clause-level Overview crosswalk (2026-10-08) | 对应的受限研究过程与原始记录 |
| Dated OSF Schema Response version reconciliation (2026-10-30) | 对应的受限研究过程与原始记录 |

**历史不回写 / Non-retroactivity:** 此语言补充不改变原始 OSF、历史样本、注册版本、计数或先前失败记录 / This explanatory layer does not modify any historical observation or external registration


Canonical research object:

- **Title:** Longitudinal Audit of Research Software Identity Propagation Across Open Scholarly Infrastructures
- **OSF Registration:** https://osf.io/5b329/overview
- **DOI:** https://doi.org/10.17605/OSF.IO/5B329
- **Associated OSF Project:** https://osf.io/wa5v8
- **Registered:** 2026-10-05
- **Registration license:** CC BY 4.0

This file maps the repository runtime to the frozen OSF Registration 5b329 in **Pair 1 (Project wa5v8 / Registration 5b329)**. The Project DOI and Registration DOI are distinct scholarly objects. This is the Study 1 contract mapping only; the separate Study 2 pair is Project AUHJF / Registration VSHWK and has its own protocol namespace. See the [2026-11-26 OSF Project–Registration crosswalk](../studies/governance/osf-object-pairing-crosswalk-2026-11-26.md). This file does not replace or silently amend either registered object.

## Current approved OSF revision — 2026-11-18

The current approved Schema Response for OSF 5b329 is [6afdcc3a7fb0a89b0e3dd7e4](https://api.osf.io/v2/schema_responses/6afdcc3a7fb0a89b0e3dd7e4/).

- Created: `2026-11-18T16:03:06.533991Z`
- Submitted: `2026-11-18T18:58:21.950303Z`
- Modified: `2026-11-18T18:58:29.183773Z`
- OSF review state: `approved`
- Updated registered response fields: `344-47` and `344-86`

The approved revision clarifies the relationship between the fixed RS01–RS10 corpus, six preregistered infrastructure layers, seven operational platforms, and the 60 object-layer analytical units per scheduled observation point. OpenAIRE and OpenAlex remain separate operational platforms within the single `discovery_graph` layer. It also explicitly identifies Research Software Identity Audit (RSIA) as supporting research-control, evidence, provenance, and reproducibility infrastructure—not an additional research object, platform, layer, or prospective observation unit.

The revision justification explicitly states that it does **not** change the five research questions, fixed corpus, six layers, seven-platform scope, 60-unit denominator, sampling strategy, observation schedule, measured variables, derived variables, primary descriptive analyses, inference criteria, missing-data handling, or non-causal interpretation.

The current prospective timing rule remains: begin after the first eligible post-registration release event; use predefined follow-up points; stop after the final preregistered follow-up point has been attempted for all ten objects across all six layers. Failed, rate-limited, missing, or unresolved attempts do not by themselves extend the window. The approved response does not enumerate numerical offsets; do not invent or backdate them.

This is an additive authority crosswalk. The original registration and the 2026-10-06 approved revision remain distinct historical objects. See [the full 2026-11-18 revision record](../studies/osf-wa5v8/day1/contract/osf-approved-revision-2026-11-18.md).

**2026-11-03 original-versus-approved-version authority:** [OSF Registration and Schema Response governance reconciliation](osf-registration-version-governance-2026-11-03.md) explicitly distinguishes the October 5 original response, October 6 approved `344-83` exploratory wording revision, current GitHub operational mapping and the unmodified 60-unit contract. This is an additive interpretation/authority index, **not** an OSF write, amendment, or claim of fresh full-byte origin-capture.

## Frozen boundaries

- fixed corpus: 10 research software objects
- fixed scope: 6 scholarly-infrastructure layers
- observation unit: software object × infrastructure layer × observation time point
- 60 object-layer units per scheduled observation point
- prospective, longitudinal, repeated-measures, observational, descriptive design
- no causal interpretation
- no inferential statistical model
- no imputation
- no global composite infrastructure score
- historical observations remain a fixed baseline
- prospective observations begin only after registration and the first eligible new release event
- exploratory/post hoc work remains explicitly labeled
- amendments and deviations are logged rather than folded back into the original contract

## Evidence rule

Missing, unresolved, rate-limited, partial, failed, or unsuccessful retrieval must not be promoted into evidence of absence unless the relevant infrastructure's observable contract explicitly supports that interpretation.

## Schedule representation

The preregistration commits the study to predefined/scheduled observation points. The OSF interface used at submission did not provide a dedicated field for enumerating concrete operational offsets.

Concrete execution times therefore belong in `schedule/` with their own timestamp and provenance. Repository-side operational schedules must not be retrospectively represented as literal preregistered offsets unless independently supported by the frozen registration.

## Authority order

1. Frozen OSF registration controls claims about what was preregistered.
2. Dated amendments control explicit post-registration changes.
3. Dated operational specifications control implementation details that do not rewrite the substantive contract.
4. Exploratory work remains labeled exploratory/post hoc.

## Clause-level Overview crosswalk (2026-10-08)

The researcher's supplied OSF Overview was compared against the live repository without rewriting the frozen registration or historical captures. The [clause-level crosswalk](osf-overview-crosswalk-2026-10-08.md) maps RQ1–RQ5, the 12 measured-variable categories, six descriptive derived analyses, prior foreknowledge, no imputation/exclusions, prospective eligibility, stopping and the experimental/exploratory boundary.

In that supplied Overview, `Other planned analysis` is marked **Updated**. Without an independently preserved OSF version history or edit timestamp, the wording must **not** be asserted to have belonged to the originally frozen registration. Existing benchmarks remain exploratory/post hoc regardless of that unresolved revision history.

This addition is explanatory, **not** an amendment or declaration that a prospective observation window has started.

## Dated OSF Schema Response version reconciliation (2026-10-30)

**Subsequent evidence update, not a new or amended frozen contract:** the original October 8 Overview crosswalk correctly stated that it lacked direct OSF revision evidence *at that time*. The [October 30 version-by-version public API reconciliation](../history/diagnostics/2026-10-30/01-osf-schema-response-version-reconciliation/README.md) now identifies the [original Schema Response](https://api.osf.io/v2/schema_responses/6ac3ae5e6da32e3d0576ed72/) and a [later approved revision](https://api.osf.io/v2/schema_responses/6ac4c12fed97b8b77ce88a9c/). Across **29** `revision_responses` keys, the extracted representations have **one changed value, `344-83` (Other planned analysis)**. Primary questions, fixed corpus/layers, counting, measured/derived variables and primary analysis wording did **not** differ in that field-level comparison.

The original `344-83` generically permitted clearly labeled exploratory/post hoc analyses; the October 6 revision made family benchmarking, engagement-metric sensitivity and tie-aware rank/percentile examples explicit. These added examples were **not present in the original version** and must not be represented as initially preregistered primary analyses. The later revision's justification is retained separately from the observed text diff. Exact revision timestamps, source URLs, field values and third-party extractor limits are in the linked record.

The original October 8 crosswalk and all historical monitoring files remain as-of records rather than silently rewritten. The schedule still has no declared concrete offsets, and neither this new provenance finding nor the OSF revision initiates a prospective observation wave.

## Dated authority-history supplement — 2026-11-27 (non-normative)

The Day 4 [schema-response list excerpts](../studies/osf-wa5v8/day4/authority-history-followup.jsonl), acquired-day 2026-11-26, show four approved responses in sequence: October 5 `6ac3ae5e6da32e3d0576ed72`, October 6 `6ac4c12fed97b8b77ce88a9c`, November 12 `6af57c509950cc35b3fe0538`, November 18 `6afdcc3a7fb0a89b0e3dd7e4`; the returned list exposes `next: null`. The earlier local authority crosswalk did not enumerate the intermediate November 12 response. Its [separate detail excerpt](../studies/osf-wa5v8/day4/authority-2026-11-12-followup.json), acquired-day 2026-11-27, shows created `2026-11-12T08:44:00.609632Z`, submitted `2026-11-12T08:58:50.391026Z`, modified `2026-11-12T08:58:57.107915Z`, updated keys `344-86` and `344-47`, and `reviews_state=approved`. Its justification describes archived RSIA support materials and explicitly states that the schedule, corpus, six layers, 60-unit denominator and primary analyses are unchanged. This is a historical authority-index reconciliation based on returned representations, not a field-by-field version diff, live provider census, new amendment, schedule declaration or a change to frozen clauses. November 18 remains the documented current approved anchor. Dated prior crosswalks and their blobs are unchanged.
