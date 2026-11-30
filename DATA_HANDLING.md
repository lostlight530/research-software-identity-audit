# Public data, privacy, and evidence handling

## Scope

This repository supports two independently governed studies of public research-software identity and open research workflow identity. This shared policy governs evidence handling, not their scientific scope.

Relevant public evidence may include, within the respective study's declared scope:

- public GitHub repositories, tags, releases, and timestamps;
- public Zenodo records and DOI metadata;
- public DataCite metadata;
- public ORCID work records and source summaries;
- public Software Heritage origins, visits, snapshots, and identifiers;
- public OpenAIRE records;
- public OpenAlex records;
- public OSF registration metadata and public archival copies;
- public workflow registry metadata and bounded workflow-execution records where required by the owning protocol.

The current studies do not require participant recruitment, private user telemetry, private communications, or behavioral tracking of visitors.

## De-identification policy

Public scholarly identifiers that are necessary to identify the research objects are preserved rather than pseudonymized.

Examples include DOI, repository URL, ORCID, public record identifier, release tag, timestamp, and public author name when directly relevant to attribution or propagation.

This is intentional: replacing canonical public identifiers would reduce reproducibility and make cross-infrastructure verification impossible.

## Do not collect or publish

Public accessibility does not authorize indiscriminate collection.

The repository must not intentionally retain:

- passwords, API keys, access tokens, cookies, session identifiers, or authorization headers;
- private or expiring share tokens when a stable public locator is available;
- IP addresses, device identifiers, analytics identifiers, or unrelated visitor telemetry;
- private email addresses, private messages, unpublished drafts, or restricted account data;
- personal information that is incidental to the infrastructure question and unnecessary for verification;
- material whose redistribution is prohibited even if it can be viewed in a browser.

If such material appears incidentally in a screenshot, response, log, or export, omit or redact it before committing evidence unless retention is necessary and separately justified.

## Evidence minimization

Capture the minimum evidence needed to verify the scholarly-infrastructure claim.

Prefer:

1. canonical public identifier or stable record URL;
2. relevant response fields;
3. retrieval timestamp and response state;
4. digest or archive reference where useful.

Avoid retaining full pages or payloads when a smaller evidence artifact proves the same point.

### 最小化采集与可复核身份 / Minimal collection with reproducible identity

保留对科研判断真正必要的来源永久链接、对象／层级、取得时间、内容哈希或归档引用、脱敏错误状态，避免在公开 PR、日志或阶段展示中复制无关私人数据；数据公开可见不等于可以无限制重分发，也不证明其在过去时点具有相同表示

Retain only relevant stable links, object/layer identity, retrieval time, content digest or archive reference, and sanitized failure state. Do not replicate unrelated private information in PRs, logs or stage displays. Public accessibility neither grants unlimited redistribution rights nor proves historical availability

## Public does not mean historical

A public live endpoint observed today is evidence of the state visible at retrieval time.

It is not automatically evidence that the same representation was visible at an earlier historical time.

Historical claims require contemporaneous capture, immutable timestamps/records, or another source whose observable contract supports the historical inference.

## Research-control repository

`research-software-identity-audit` and its scholarly records are public meta-level evidence about the research infrastructure.

They may be recorded for provenance and scholarly-object propagation, but they are not an eleventh member of the fixed ten-object sample.
