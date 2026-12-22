# Citation and identifier guidance

This research project has multiple linked scholarly identifiers with **different referents**. Cite the identifier for the actual object used; do not interchange the frozen study, evolving software family, and exact archived release.

## Frozen research designs — OSF Study Registrations

**Study 1 — Research software identity propagation**  
Jiang, X. (2026). _Longitudinal Audit of Research Software Identity Propagation Across Open Scholarly Infrastructures_. OSF Study Registration. https://doi.org/10.17605/OSF.IO/5B329

**Study 2 — Open research workflow identity**  
Jiang, X. (2026). _Longitudinal Audit of an Open Research Workflow Across Scholarly Infrastructures_. OSF Study Registration. https://doi.org/10.17605/OSF.IO/VSHWK

Each Registration DOI identifies its own **preregistered study contract**, not the GitHub software runtime or its associated Project DOI. The current approved protocol authorities remain the respective OSF Schema Responses. The two Project–Registration pairs are indexed in the [2026-11-26 crosswalk](../studies/governance/osf-object-pairing-crosswalk-2026-11-26.md).

## Associated OSF Project records — distinct from Study Registrations

- **Study 1 Project:** Research Software Identity Propagation project, OSF wa5v8. https://doi.org/10.17605/OSF.IO/WA5V8
- **Study 2 Project:** Open Research Workflow project, OSF AUHJF. https://doi.org/10.17605/OSF.IO/AUHJF

Use these Project DOIs when citing the project-level records; do not substitute them for the Registration DOIs when citing the frozen study plans.

## Research-control software — concept DOI

Use **https://doi.org/10.5281/zenodo.23166490** when referring to the evolving `research-software-identity-audit` software family **across releases**.

The repository Zenodo badge intentionally points to this concept DOI. It does not identify a particular version and does not turn the repository into RS11.

## Exact archived software versions

| GitHub release tag | Published (UTC) | Zenodo version DOI |
| --- | --- | --- |
| `beta` | 2026-10-05T15:45:45Z | [`10.5281/zenodo.23166491`](https://doi.org/10.5281/zenodo.23166491) |
| `v2026.10-initial-research-runtime` | 2026-10-06T02:48:16Z | [`10.5281/zenodo.23176748`](https://doi.org/10.5281/zenodo.23176748) |
| `v2026.10-evidence-reconciliation` | 2026-10-10T15:45:40Z | [`10.5281/zenodo.23284570`](https://doi.org/10.5281/zenodo.23284570) |
| `v2026.10-evidence-integrity` | 2026-10-18T04:38:57Z | [`10.5281/zenodo.23446162`](https://doi.org/10.5281/zenodo.23446162) |
| `v2026.10-control-lifecycle-reconciliation` | 2026-10-31T15:55:06Z | [`10.5281/zenodo.23839900`](https://doi.org/10.5281/zenodo.23839900) |
| [`v2026.11-nov15-identity-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.11-nov15-identity-reconciliation) | 2026-11-15T15:55:57Z | [`10.5281/zenodo.24249720`](https://doi.org/10.5281/zenodo.24249720) |
| [`v2026.12-dec10-day16-governance-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12-dec10-day16-governance-reconciliation) | 2026-12-10T08:14:39Z | [`10.5281/zenodo.25039788`](https://doi.org/10.5281/zenodo.25039788) |
| [`v2026.12.20`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12.20) | 2026-12-20T09:35:46Z | [`10.5281/zenodo.25446011`](https://doi.org/10.5281/zenodo.25446011) |

This table indexes the six release identities in the December 1 GitHub release-list review and the two subsequent December release identities documented in the [December 21 readback](identifiers.yaml). The November 15 row is supported by the November 26 retained registry representations; the two December rows have their own dated GitHub, Zenodo and DataCite references in that identifier index. For the current verified archive pointer, see [canonical identifiers](README.md#canonical-identifiers). Neither this index nor its later updates establish a fresh provider-wide census or archive-byte verification. The November 17 unknown remains preserved below as history.

The October 10 version DOI was registered at DataCite on `2026-10-10T15:45:48Z`; the October 6 initial-runtime DOI was registered `2026-10-06T02:48:21Z`. Use the **version DOI** when citing the exact archived snapshot actually used. Do not substitute the concept DOI or preregistration DOI for that snapshot.

**Software author:** lightlost — [ORCID `0009-0001-3617-0832`](https://orcid.org/0009-0001-3617-0832).

## Archived metadata discrepancy — not silently repaired

The October 10 `v2026.10-evidence-reconciliation` immutable GitHub tag was published with `CITATION.cff` and `codemeta.json` still describing the **previous October 6 version**. The version identity and registered DOI above were separately verified against the actual GitHub Release, [Zenodo record](https://zenodo.org/api/records/23284570) and [DataCite registration](https://api.datacite.org/dois/10.5281/zenodo.23284570).

Current `main` citation metadata was reconciled on October 11 to refer to the **latest archived release**, but this later edit **does not change the archived tag**. See [RELEASE_POLICY.md](../RELEASE_POLICY.md#archived-evidence-reconciliation-release--2026-10-10) for the correction note and the independent concept-DOI `HasVersion` vs version-DOI `IsVersionOf` difference.

The live `main` may contain work merged after the latest archival release; such later changes are **not part of the previous archived version** merely because the live citation metadata names that release.

## Boundary rule

OSF Project DOI, OSF Study Registration DOI, Zenodo concept DOI, Zenodo release DOI, GitHub repository URL, ORCID and downstream registry identifiers refer to non-equivalent objects. No release here adds an eleventh object to the fixed RS01–RS10 sample or proves scientific validation, reuse or a prospective timepoint.

## Later verified control-software release — October 18, 2026

The consolidated archive table above includes later releases. In the historical October 18 review, the **fourth control GitHub Release** was independently verified after the morning pre-package review:

| New GitHub release tag | GitHub published (UTC) | New Zenodo exact-version DOI |
| --- | --- | --- |
| [`v2026.10-evidence-integrity`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.10-evidence-integrity) | **2026-10-18T04:38:57Z** | **[`10.5281/zenodo.23446162`](https://doi.org/10.5281/zenodo.23446162)** |

Zenodo confirms `conceptdoi=10.5281/zenodo.23166490`, and DataCite registered `10.5281/zenodo.23446162` at **2026-10-18T04:39:02Z** with `IsVersionOf` the same concept. The **new immutable October 18 tag still embeds October 10 version metadata** in `CITATION.cff` and `codemeta.json`. We retain that archived discrepancy and have only aligned **later live `main`** with the now-existing October 18 DOI; this does not change tag bytes or an already-created Zenodo ZIP.

See [2026-10-18 release identity reconciliation](../history/documentation/scholarly-reviews/release-identity-reconciliation-2026-10-18.md). Cite the **exact Oct 18 version DOI** for that archive and keep the concept DOI for the evolving research-control software family. The [OSF registration DOI](https://doi.org/10.17605/OSF.IO/5B329) continues to identify the frozen study design alone.

## Fifth control-software archive — October 31, 2026 (verified November 1)

The earlier October 18 text above is an as-of historical statement. A fifth GitHub control-software release now exists:

| GitHub release tag | Published (UTC) | Zenodo exact-version DOI |
| --- | --- | --- |
| [`v2026.10-control-lifecycle-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.10-control-lifecycle-reconciliation) | `2026-10-31T15:55:06Z` | [`10.5281/zenodo.23839900`](https://doi.org/10.5281/zenodo.23839900) |

This is **one new version of the independent control software**, under the unchanged family concept DOI `10.5281/zenodo.23166490`. The version's [DataCite registration](https://api.datacite.org/dois/10.5281/zenodo.23839900) reports `IsVersionOf` the concept. The already published Git tag embedded October 18 `CITATION.cff` / `codemeta.json` metadata; this dated correction updates current `main` citation pointers **after** the release without altering immutable tagged or archived bytes. See [release policy correction history](../RELEASE_POLICY.md#postpublication-october-31-control-lifecycle-release--november-1-citation-reconciliation) and [November 1 bounded evidence record](../history/diagnostics/2026-11-01/01-periodic-identity-infrastructure-recheck/README.md) for provenance limitations.

The OSF preregistration DOI still refers to the frozen study design; no RS11, qualifying prospective event, new layer, unplanned timepoint or artificial DOI is introduced by this citation correction.

## November 17, 2026 GitHub-versus-Zenodo reconciliation / 2026-11-17 GitHub 与 Zenodo 版本身份校准

**Historical as-of state:** the unknown below was resolved by the November 26 reconciliation later in this file; it is not current citation guidance.

- **GitHub fact / GitHub 事实:** The repository has a later GitHub Release, [`v2026.11-nov15-identity-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.11-nov15-identity-reconciliation), published 2026-11-15T15:55:57Z / 已存在 11 月 15 日发布的新 GitHub Release
- **Version DOI boundary / DOI 边界:** The last exact Zenodo version DOI independently documented by this repository's prior release reconciliation is `10.5281/zenodo.23839900`, belonging to the **October 31** release, not the November 15 tag / 已核实的 10 月 31 日 Zenodo DOI 不得转嫁给 11 月 15 日发行版
- **Unknown / 未核实:** No new Zenodo exact-version DOI for the November 15 GitHub Release was established in this November 17 review, so cite the November 15 GitHub tag URL for that precise GitHub object until its Zenodo archive identity is independently verified / 未核实新 DOI 前，精确引用 11 月 15 日 GitHub Release 链接
- **No retroactive edits / 不追溯改写:** No OSF preregistration change, RS11 addition, prospective observation, archive-byte revision, or automatically updated `CITATION.cff` / `codemeta.json` version identity follows from this documentation correction / 文档修正不改变冻结合同、研究总体、历史归档或机器元数据

## November 26, 2026 — current-main OSF pair metadata scope update

The live main-branch `CITATION.cff` and `codemeta.json` describe the shared CONTROL repository as supporting both OSF study pairs. As inspected on December 1, CFF explicitly lists both Study Registration DOIs, while CodeMeta uses the software concept DOI as its identifier and describes the two studies in prose. The two formats need not carry identical fields. This is a **current-main metadata clarification after the October 31, 2026 archived release**. It does not rewrite the October 31 Git tag or its Zenodo version archive; that immutable archived package is not retroactively claimed to contain the later VSHWK registration DOI or this two-pair description.

No new GitHub Release or Zenodo version DOI is created by this update. Cite the exact archive when referring to the October 31 software version, and cite the OSF Project / Study Registration DOI appropriate to the scholarly object being discussed. The four-object mapping and DataCite source-fidelity limits are recorded in the [2026-11-26 OSF pair crosswalk](../studies/governance/osf-object-pairing-crosswalk-2026-11-26.md).

## 2026-11-26 — sixth CONTROL release identity reconciliation (Day 3)

This is a later correction to the bounded November 17 unknown, not a claim that the DOI was verified then. GitHub Release [v2026.11-nov15-identity-reconciliation](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.11-nov15-identity-reconciliation) was published at `2026-11-15T15:55:57Z`. The [Zenodo record 24249720](https://zenodo.org/api/records/24249720) reports creation `2026-11-15T15:56:01.850820+00:00`, exact version `v2026.11-nov15-identity-reconciliation`, version DOI [10.5281/zenodo.24249720](https://doi.org/10.5281/zenodo.24249720), and unchanged concept DOI `10.5281/zenodo.23166490`. [DataCite](https://api.datacite.org/dois/10.5281%2Fzenodo.24249720) returns the exact DOI, findable state and IsVersionOf link to the concept. The external extracts have acquisition day 2026-11-26; original provider HTTP bytes and exact acquisition time are not retained. The ZIP was not locally downloaded or rehashed.

The immutable November 15 tag embeds the October 31 version/date in CFF and CodeMeta and the older version DOI in CFF. The exact tagged blob receipts and registry excerpts are retained in the [Day 3 evidence package](../studies/osf-wa5v8/day3/evidence/2026-11-26/01-periodic-identity-infrastructure-recheck/README.md). Current-main citation pointers are aligned to the verified November 15 archive without changing the immutable tag, archived ZIP, original November 17 review, either OSF contract, or the newer main-only two-study description. No new DOI, tag or release is minted. CONTROL remains outside the fixed ten-object corpus.
