## Change classification

Select every applicable class:

- [ ] Documentation / existing template maintenance (no executable or scientific schema change)
- [ ] Scholarly metadata / citation
- [ ] Operational specification
- [ ] Schema / validation tooling
- [ ] Prospective observation
- [ ] Evidence / provenance
- [ ] Derived analysis
- [ ] Amendment
- [ ] Deviation
- [ ] Exploratory / post hoc work
- [ ] Release / archival maintenance

## Summary

Describe the change, its owning study (5b329 / VSHWK) or shared CONTROL scope, and why the existing files need it. Identify base/head revisions and any new paths with their necessary roles.

## Documentation / template change gate (if selected above)

- [ ] Only documentation/navigation or non-executable template guidance was edited; **no research data, raw evidence, baseline, observation, schema, schedule, executable tooling, release, or citation identity metadata** changed.
- [ ] Existing dated source reports, correction history, and evidence paths remain intact.
- [ ] New explanatory statements point to their owning source rather than upgrading monitoring to prospective evidence.
- [ ] New and changed relative links were checked against the proposed branch tree.
- [ ] Any validation **not executed** is explicitly marked not executed (advisory CI is not scientific validation).
- [ ] The [documentation ownership map](../docs/README.md) remains consistent with the actual changed paths; confirmed file debt is repaired in its owner without redundant documents.

## Research-contract impact

- Affected approved registration / response (or not applicable):
- Does this change alter either frozen OSF preregistration? **No / Yes**
- If yes, stop: the frozen registration itself cannot be silently rewritten. Record a post-registration amendment instead.
- Does this change alter an operational schedule, schema, counting rule, or analysis implementation?
- Related amendment/deviation IDs, if any:

## Corpus boundary

- [ ] No object outside `RS01`–`RS10` is introduced into the fixed study corpus.
- [ ] This research-control repository is not treated as `RS11`.

## Study records / 研究记录

Both studies have been active since [Pacific Day 0 (2026-11-23)](../studies/README.md#independent-study-runtime-and-prospective-eligibility). 两项研究均自 Pacific Day 0（2026-11-23）开展，独立保留各自的研究记录

## Study 1 timepoint / Study 1 时间点 (when applicable / 适用时)

- [ ] For a scheduled observation batch, link the verified first eligible release, the applicable predeclared schedule point and the read-back precollection declaration. Record diagnostics and candidate reviews as such.
- [ ] 对按预声明计划执行的观测批次，关联经核实的首个适格发布、适用时间点和经回读的采集前声明；诊断与候选审查按实际类型记录

## Study 2 Cycle / Study 2 周期 (when applicable / 适用时)

- [ ] One Project 490 case, two registered v9 lineages, eight layers, and manifest-scoped endpoint accounting remain distinct.
- [ ] Actual event/review trigger and committed precollection intent precede any new cycle acquisition; no calendar-triggered or backfilled cycle.
- [ ] 新 Cycle 采集前记录实际事件或审查触发及已提交的采集前意图，不按日历自动触发，不回填周期。分别保留 Project 490、两条已注册 v9 谱系、八层与清单端点统计

## Evidence and provenance

- [ ] New acquisitions include precollection intent, verified bounded checkpoints and evidence references; original response/collector failure and unknown attempt counts remain distinguishable.
- [ ] Failed/incomplete attempts remain represented.
- [ ] Historical state is not inferred from a later live endpoint.
- [ ] Raw evidence, derived results, and interpretation remain distinguishable.

## Analysis boundary

- [ ] Missing/unresolved evidence is not promoted to absence without contract support.
- [ ] No silent imputation is introduced.
- [ ] Exploratory/post hoc analysis is labeled.
- [ ] No unsupported causal or population-level inference is introduced.

## Scholarly metadata

- [ ] DOI roles remain correct: OSF preregistration vs Zenodo concept vs Zenodo version DOI.
- [ ] ORCID attribution remains correct.
- [ ] Metadata files are updated if release identity changed.

## Validation

List actual preflight commands or bounded equivalents, changed-file and dependency checks, exact-head CI/advisory outcomes, custody reachability, and known limitations. Mark unexecuted checks explicitly. State rollback scope; preserve original source ancestry when required by the existing [maintenance closure](../docs/record-path-conventions.md#repository-maintenance-closure-and-preflight).
