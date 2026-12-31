# Release and Archival Policy

This repository treats `main` as the current operational research state and
release tags as immutable point-in-time snapshots.

## Policy

- Create a release only from a reviewed and merged `main` revision.
- Do not move or rewrite an existing release tag to include later work.
- A release records repository state at publication time; it does not rewrite prior baseline, evidence, or preregistration history.
- Confirm citation, author, license, DOI-role, and related-identifier metadata before archival publication.
- Keep Zenodo concept DOI and version DOI semantically distinct.
- Add a version-specific DOI to release metadata only after that DOI actually exists.
- Preserve failed, partial, unresolved, and rate-limited research states in archived records.
- A release is not evidence that a scheduled observation executed or that a scientific conclusion is valid.

## Publication identities and longitudinal evidence / 出版身份与长期研究证据

For the latest verified exact-version archive identity and its dated verification limits, use [canonical identifiers](scholarly/README.md#canonical-identifiers) and the [exact archived versions table](scholarly/CITATION.md#exact-archived-software-versions), rather than treating a historical release review below as the current pointer. Neither this policy nor the live metadata asserts that subsequent main commits are in the archive.

**中文**：CONTROL 软件系列的 concept DOI `10.5281/zenodo.23166490` 与已有具体版本的 version DOI 不等同；在 2026-12-01 的历史有界发行列表核对中，当时最新 GitHub 发行版为 `v2026.11-nov15-identity-reconciliation`，其已有归档身份为 `10.5281/zenodo.24249720`（11 月 26 日保留的证据）；两项 OSF Study Registration DOI（`10.17605/OSF.IO/5B329`、`10.17605/OSF.IO/VSHWK`）及各自 Project DOI 是独立科研对象；GitHub Release、归档字节、机器元数据、实时 main 和研究 observation 必须分别核对，出版不自动证明观察或科学效度

**English**: The CONTROL software family concept DOI `10.5281/zenodo.23166490` is distinct from exact version DOIs. The historical December 1 bounded GitHub release-list review identified `v2026.11-nov15-identity-reconciliation`; its documented archive DOI `10.5281/zenodo.24249720` comes from retained November 26 registry representations, not a new origin census or byte verification. The October 31 version retains its own DOI `10.5281/zenodo.23839900`. Cite each of the two separate OSF Study Registrations and associated Projects by its own identity; see [citation guidance](scholarly/CITATION.md). A tag, archive, CFF/CodeMeta pointer, observation and live main are distinct. Preserve sample/case, layer, version, clocks and failures under the applicable independent contract.

## Existing archive

The initial research-runtime release is:

- GitHub tag: `beta`
- title: `Beta— Research Runtime Bootstrap`
- release date: 2026-10-05
- Zenodo concept DOI: `10.5281/zenodo.23166490`
- archived beta DOI: `10.5281/zenodo.23166491`

The archived beta remains a historical snapshot.

Later changes to `main` must be represented by a later release if they are to
be included in a new archival snapshot.

## Metadata sources

For future GitHub-to-Zenodo releases:

- `.zenodo.json` is the Zenodo-specific archival metadata surface;
- `CITATION.cff` is the repository citation surface;
- `codemeta.json` is the general software metadata surface;
- `scholarly/identifiers.yaml` records identifier roles and provenance.

These files should agree on core repository metadata before a release is
published.

The current main-branch `.zenodo.json` is a future archival metadata input, not an assertion about metadata already deposited for a prior version. Its scope covers the two distinct OSF Project–Registration pairs in the [dated identity crosswalk](studies/governance/osf-object-pairing-crosswalk-2026-11-26.md). Supplement relationships retain the two registration DOI and associated Project URL pairs separately. Changing the input does not mint a DOI, publish a release, modify a deposit, or retrospectively correct archived metadata. At the next actual release, independently verify the deposited metadata and archive identity.

## Later formal runtime archive — 2026-10-06

The initial beta listing above is a historical snapshot, not a claim that the beta is the only published version.

- GitHub tag: `v2026.10-initial-research-runtime`
- GitHub published: `2026-10-06T02:48:16Z`
- Zenodo version DOI: `10.5281/zenodo.23176748`
- Existing concept DOI: `10.5281/zenodo.23166490`
- DataCite registered: `2026-10-06T02:48:21Z`

This is an **already archived** release, not a release performed by this documentation update. The original beta DOI `10.5281/zenodo.23166491` remains valid for citing that exact beta. For both version identities, see [scholarly/CITATION.md](scholarly/CITATION.md) and [scholarly/identifiers.yaml](scholarly/identifiers.yaml).

## Archived evidence-reconciliation release — 2026-10-10

The following is an **already published** immutable control-software release:

- GitHub tag: `v2026.10-evidence-reconciliation`
- GitHub release title: `Evidence & Scholarly Identity Reconciliation`
- GitHub published: `2026-10-10T15:45:40Z`
- Zenodo record: `23284570`, created `2026-10-10T15:45:46.175611Z`
- Zenodo version DOI: `10.5281/zenodo.23284570`
- DataCite version DOI registered: `2026-10-10T15:45:48Z`
- Unchanged repository concept DOI: `10.5281/zenodo.23166490`

Public identity evidence: [GitHub release](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.10-evidence-reconciliation), [Zenodo version record](https://zenodo.org/api/records/23284570), [DataCite version DOI](https://api.datacite.org/dois/10.5281/zenodo.23284570).

### Version-tag metadata discrepancy and later correction

The **already published, immutable** `v2026.10-evidence-reconciliation` tag still contains a `CITATION.cff` `version`, `date-released` and first version DOI, plus a `codemeta.json` `version`/`datePublished`, from **`v2026.10-initial-research-runtime` (October 6)**. See [tagged CITATION.cff](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-evidence-reconciliation/CITATION.cff) and [tagged codemeta.json](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-evidence-reconciliation/codemeta.json).

This is a genuine **archived-embedded citation metadata drift**, not an error in the existence of DOI `10.5281/zenodo.23284570`, which was independently registered. The **2026-10-11 live-main reconciliation** corrects current repository citation and CodeMeta pointers and documents the discrepancy; it **does not rewrite, move, or repair the tagged archival bytes**. For exact-archive citations use the registered version DOI and its actual GitHub release tag.

At the independent October 11 public comparison, Zenodo's [versions endpoint](https://zenodo.org/api/records/23284570/versions?allversions=true) enumerated **three** control-software versions, while the public DataCite [concept DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.23166490) exposed `HasVersion` relationships only for the first **two**. DataCite's newly registered **version DOI** does independently expose `IsVersionOf=10.5281/zenodo.23166490`. This is a **bounded registry relation inconsistency**, not evidence that the third DOI is absent, nor a known sync mechanism or propagation-latency measurement.

These control-software releases are not RS01–RS10 eligible new-release events, and none starts the preregistered prospective dataset by itself.

## October 18, 2026 pre-package readiness — no new release

[The dated release-readiness review](history/documentation/scholarly-reviews/release-readiness-2026-10-18.md) checks the existing 3 control-software Release identities, concept/version DOI roles, citation/CodeMeta/Zenodo metadata boundaries, and actual pending archival gates. It does **not** change the immutable October 10 tag, predict a new DOI, publish a Release, or classify supplementary platform diagnostics as eligible prospective observations. Treat all unchecked items in the review as **not performed**, even when normal advisory CI succeeds.

## Postpublication October 18 evidence-integrity release — dated reconciliation

**This section was appended after the release.** The previous same-day [pre-package readiness](history/documentation/scholarly-reviews/release-readiness-2026-10-18.md) is retained as an **earlier** assessment, not erased or rewritten to pretend the future release already existed at that time.

- GitHub Release `v2026.10-evidence-integrity`: published **2026-10-18T04:38:57Z**, tagged source commit `a78e5fdcac843c7752b2122f68267688a44674ef`, independently compared with prepublication `main` as **identical**.
- Zenodo exact version record **23446162**, version DOI [`10.5281/zenodo.23446162`](https://doi.org/10.5281/zenodo.23446162), created **2026-10-18T04:39:01.101885Z**; stable **concept DOI** remains `10.5281/zenodo.23166490`.
- [DataCite](https://api.datacite.org/dois/10.5281/zenodo.23446162) reports registration **2026-10-18T04:39:02Z**, state `findable` and `IsVersionOf=10.5281/zenodo.23166490`.
- Zenodo exposes one ZIP (**1,392,684 bytes**) with provider-reported MD5 `dbc5b4bdbd5e5fbb3b6fb6eb5ec44fa3`. The actual ZIP was **not downloaded and locally rehashed** during this review.
- **New immutable-tag citation drift:** [October 18 tagged `CITATION.cff`](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-evidence-integrity/CITATION.cff) and [tagged CodeMeta](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-evidence-integrity/codemeta.json) embedded the earlier **October 10** version metadata. This new defect is independently verified and **not retroactively repaired in old archival bytes**.
- The *later live-main* `CITATION.cff`/`codemeta.json` correction to the new verified version DOI and date is a **different state** from the tagged archive. Dated evidence and corrective provenance: [scholarly/release-identity-reconciliation-2026-10-18.md](history/documentation/scholarly-reviews/release-identity-reconciliation-2026-10-18.md).

**Mandatory future release safeguard:** before creating the next immutable release, validate the exact proposed **tagged** `CITATION.cff` version/date/DOI and CodeMeta version/date against the intended new version; **never invent a Zenodo version DOI before registration**, and independently recheck after publication. A post-release live-`main` metadata fix is **not** tag repair or archival verification. The audit-control release is not RS11 and never automatically triggers a scheduled prospective observation.

## Postpublication October 31 control-lifecycle release — November 1 citation reconciliation

**Dated addendum, not a modification of an earlier release, original evidence or OSF contract.** The research-control software published its fifth GitHub Release [`v2026.10-control-lifecycle-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.10-control-lifecycle-reconciliation) at `2026-10-31T15:55:06Z` from `5a77820a44729aeb21da41542ed6769bf3a967c5`. The [new Zenodo version](https://zenodo.org/api/records/23839900) was created at `2026-10-31T15:55:10.659035Z`, with exact-version DOI **`10.5281/zenodo.23839900`** and unchanged concept DOI **`10.5281/zenodo.23166490`**. [DataCite](https://api.datacite.org/dois/10.5281/zenodo.23839900) separately represents the exact DOI with `IsVersionOf` relation to this concept.

**Actual archived-tag discrepancy:** the Git tag's [`CITATION.cff`](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-control-lifecycle-reconciliation/CITATION.cff) and [`codemeta.json`](https://github.com/lostlight530/research-software-identity-audit/blob/v2026.10-control-lifecycle-reconciliation/codemeta.json) still point to the prior `v2026.10-evidence-integrity` / October 18 identity and DOI. This is an embedded snapshot metadata mismatch, **not** an invalid new DOI. It is retained as an immutable historical fact, and the tag and Zenodo deposit must not be moved or rewritten. The following *later* live-`main` correction updates only `CITATION.cff` and `codemeta.json` to the already-existing October 31 version identity and keeps the archived discrepancy documented.

Evidence boundary: these source extracts have UTC-day-granular `acquired_at=2026-11-01` and do not preserve independent origin-HTTP raw bytes or server receipt clocks; the GitHub tag SHA and source files were checked via the connected GitHub API. [Dated November 1 diagnostic](history/diagnostics/2026-11-01/01-periodic-identity-infrastructure-recheck/README.md) keeps source locators, individual SHA comparisons, six external failures and unresolved discovery state. This release is **CONTROL, not RS11**; it does **not** initiate preregistered prospective sampling or create another research layer.

## 2026-11-26 — sixth CONTROL release identity reconciliation (Day 3)

This is a later correction to the bounded November 17 unknown, not a claim that the DOI was verified then. GitHub Release [v2026.11-nov15-identity-reconciliation](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.11-nov15-identity-reconciliation) was published at `2026-11-15T15:55:57Z`. The [Zenodo record 24249720](https://zenodo.org/api/records/24249720) reports creation `2026-11-15T15:56:01.850820+00:00`, exact version `v2026.11-nov15-identity-reconciliation`, version DOI [10.5281/zenodo.24249720](https://doi.org/10.5281/zenodo.24249720), and unchanged concept DOI `10.5281/zenodo.23166490`. [DataCite](https://api.datacite.org/dois/10.5281%2Fzenodo.24249720) returns the exact DOI, findable state and IsVersionOf link to the concept. The external extracts have acquisition day 2026-11-26; original provider HTTP bytes and exact acquisition time are not retained. The ZIP was not locally downloaded or rehashed.

The immutable November 15 tag embeds the October 31 version/date in CFF and CodeMeta and the older version DOI in CFF. The exact tagged blob receipts and registry excerpts are retained in the [Day 3 evidence package](studies/osf-wa5v8/day3/evidence/2026-11-26/01-periodic-identity-infrastructure-recheck/README.md). Current-main citation pointers are aligned to the verified November 15 archive without changing the immutable tag, archived ZIP, original November 17 review, either OSF contract, or the newer main-only two-study description. No new DOI, tag or release is minted. CONTROL remains outside the fixed ten-object corpus.

## 2027-01-01 Shanghai — December 31 current-main citation reconciliation

The exact GitHub [`v2026.12.31`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12.31) release and its registered version DOI [10.5281/zenodo.25827753](https://doi.org/10.5281/zenodo.25827753) were read back after publication. The current-main CFF and CodeMeta pointers now describe that archived version, with the unchanged concept DOI and distinct OSF identities. The original Git tag, deposited archive, historical metadata and study evidence are not modified. The registry readback scope and Zenodo API response limit are separately recorded in [the scholarly identifier index](scholarly/identifiers.yaml).
