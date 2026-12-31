# Scholarly identity and archival surfaces

This repository participates in a wider scholarly-object graph, but each surface has a distinct role.

Historical dated reviews are now in the [scholarly review archive](../history/documentation/scholarly-reviews/README.md). The original historical path strings in identifiers.yaml are retained; the [migration ledger](../history/migrations/path-migration-2026-12-02.csv) resolves those locators without changing historical metadata.

## Canonical identifiers

- **GitHub repository:** https://github.com/lostlight530/research-software-identity-audit
- **Zenodo concept DOI (all versions):** https://doi.org/10.5281/zenodo.23166490
- **Latest verified exact-version DOI / 最新已核实版本 DOI:** [10.5281/zenodo.25827753](https://doi.org/10.5281/zenodo.25827753) for GitHub [`v2026.12.31`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12.31), published 2026-12-31T08:49:43Z at fixed commit [`a525643`](https://github.com/lostlight530/research-software-identity-audit/commit/a52564359d00e53391762829937df19b056fe8ca). Direct [DataCite readback](https://api.datacite.org/dois/10.5281/zenodo.25827753) on 2026-12-31 UTC / 2027-01-01 Shanghai confirmed findable Software, exact version and concept relation. The Zenodo record API returned HTTP 403 during this separate check; no archive bytes were obtained or replayed. This is a CONTROL software identity, not an observation or a change to either OSF contract.
- **December 20 verified exact-version DOI / 12 月 20 日已核实版本 DOI:** [10.5281/zenodo.25446011](https://doi.org/10.5281/zenodo.25446011) for GitHub [`v2026.12.20`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12.20), published 2026-12-20T09:35:46Z. Read back from [Zenodo record 25446011](https://zenodo.org/api/records/25446011) and [DataCite](https://api.datacite.org/dois/10.5281/zenodo.25446011) on 2026-12-21. The exact-version DOI is separate from the concept DOI and both OSF registrations; archive bytes were not downloaded or replayed.
- **December 10 exact-version DOI:** [10.5281/zenodo.25039788](https://doi.org/10.5281/zenodo.25039788) for [`v2026.12-dec10-day16-governance-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.12-dec10-day16-governance-reconciliation), published 2026-12-10T08:14:39Z; same concept DOI.
- **Historical November exact-version DOI / 十一月历史版本 DOI:** [10.5281/zenodo.24249720](https://doi.org/10.5281/zenodo.24249720) — Zenodo record 24249720, version `v2026.11-nov15-identity-reconciliation`; November 26 retained registry representations. The earlier November 17 unknown is resolved in the [dated reconciliation](../RELEASE_POLICY.md#2026-11-26--sixth-control-release-identity-reconciliation-day-3); the exact original provider acquisition clock and archive byte verification remain unavailable.
- **Latest GitHub Release in the 2026-12-01 bounded repository release-list review:** [`v2026.11-nov15-identity-reconciliation`](https://github.com/lostlight530/research-software-identity-audit/releases/tag/v2026.11-nov15-identity-reconciliation) — published 2026-11-15T15:55:57Z. The [Day 8 recheck](../studies/osf-wa5v8/day8/monitoring/2026-12-01/01-independent-periodic-recheck/record.json) retains the same version DOI literal from a November 26 extract; this is not proof of a newly created deposit or current provider-wide census.
- **Previous October 31 exact-version DOI:** https://doi.org/10.5281/zenodo.23839900 — retained November 1 reconciliation.
- **Historical October 18 evidence-integrity version DOI / 10 月 18 日历史版本 DOI:** https://doi.org/10.5281/zenodo.23446162
- **Previous evidence-reconciliation release DOI (2026-10-10):** https://doi.org/10.5281/zenodo.23284570
- **Previous initial-runtime release DOI:** https://doi.org/10.5281/zenodo.23176748
- **Zenodo historical beta release DOI:** https://doi.org/10.5281/zenodo.23166491
- **Study 1 OSF Project:** https://osf.io/wa5v8/ · Project DOI https://doi.org/10.17605/OSF.IO/WA5V8
- **Study 1 OSF Registration:** https://osf.io/5b329/overview · Registration DOI https://doi.org/10.17605/OSF.IO/5B329
- **Study 2 OSF Project:** https://osf.io/auhjf/ · Project DOI https://doi.org/10.17605/OSF.IO/AUHJF
- **Study 2 OSF Registration:** https://osf.io/vshwk/overview · Registration DOI https://doi.org/10.17605/OSF.IO/VSHWK
- **Two-pair crosswalk:** [OSF Project–Registration mapping and DataCite Commons reconciliation](../studies/governance/osf-object-pairing-crosswalk-2026-11-26.md)
- **Author ORCID:** https://orcid.org/0009-0001-3617-0832

Machine-readable identifier roles and dated representations are recorded in [identifiers.yaml](identifiers.yaml), including the later November 26 release reconciliation recorded as a derived index entry on December 1. Its original October 7 fields remain dated, not current pointers. Human citation guidance is in [CITATION.md](CITATION.md).

**2026-11-15 maintainer-interface cross-platform crosswalk:** [ORCID / DataCite / OpenAIRE / OpenAlex / WorkflowHub / OSF count and identifier reconciliation](../history/documentation/scholarly-reviews/maintainer-interface-crosswalk-2026-11-15.md) compares the separately sourced 102-known-DOI direct request cohort with the supplied 103-DOI DataCite ORCID facet, records two independent OSF Registration/Project pairs and OpenAlex version-aggregation semantics, and preserves unresolved membership/clock gaps. This is interpretive, non-prospective, not an amendment, provider recapture, new DOI or scientific adoption result.

## Zenodo role

The Zenodo concept DOI identifies the evolving repository across versions.

Each version DOI identifies a specific immutable release, whereas the concept DOI identifies the evolving software family.

The repository badge therefore links to the concept DOI:

`10.5281/zenodo.23166490`

while the archived beta snapshot is identified by:

`10.5281/zenodo.23166491`

At the October 18 cutoff, the latest verified archived version was `v2026.10-evidence-integrity`, version DOI `10.5281/zenodo.23446162`; the October 10 `v2026.10-evidence-reconciliation` archive remains a historical release. The October 31 version and November 15 GitHub release are separate later objects listed above / 该句仅保留 10 月 18 日的历史观察口径，后续版本不应被倒填到旧截点 See [citation guidance](CITATION.md) and the [archived citation metadata discrepancy](../RELEASE_POLICY.md#archived-evidence-reconciliation-release--2026-10-10).

Future releases must preserve this concept/version distinction.

## OSF role

There are **two independent Project–Registration pairs**: wa5v8 / 5b329 for Study 1, and AUHJF / VSHWK for Study 2. Each Project DOI identifies a project-level metadata/materials surface; each Registration DOI identifies the corresponding preregistered study plan and its revision history. The Project and Registration DOIs are not interchangeable.

Project descriptions and DataCite Work descriptions are descriptive metadata, not protocol amendments. For Study 2, the supplied DataCite Commons AUHJF Work description differs from the verbatim OSF Project Description snapshot retained in `studies/osf-vshwk/public-project-description.md`; the field-level relationship and synchronization clock are unknown. The approved VSHWK Schema Response remains protocol authority. See the [dated pair crosswalk](../studies/governance/osf-object-pairing-crosswalk-2026-11-26.md).

**External platform lifecycle notice (not an OSF contract update):** [OSF's Projects-transition guidance](https://help.osf.io/article/727-osf-projects-transition) announces that existing OSF Projects will become read-only on **2027-02-19**; its [registration-specific guidance](https://help.osf.io/article/770-registrations) explicitly states that registrations/preregistrations continue unaffected. This is future provider policy, **not** a witnessed change to this project's October 2026 status. The GitHub research runtime and Zenodo archives remain separate operating and citation surfaces. Verify provider policy again before future workflow changes.

Neither OSF Project DOI nor OSF Registration DOI is interchangeable with a Zenodo software DOI.

## Scholarly-object boundary

GitHub repository identity, Zenodo concept record, Zenodo version record, OSF registration, OSF project, ORCID attribution, and downstream discovery records are related but non-equivalent scholarly objects.

## October 10 supplementary verification and correction

The [dated scholarly-infrastructure reconciliation](../history/documentation/scholarly-reviews/infrastructure-review-2026-10-10.md) records independently accessible RSD software/person/ten-software project links, the publicly searchable control-repository RRID `SCR_029105`, open upstream RSD Issues #1870/#1871, still-open rseng PR #498, DataCite concept/version DOI relations, and explicit OpenAIRE/SWH/OpenAlex access or interface uncertainties. It does **not** imply institutional accreditation, formal collaboration, platform account login verification, or scientific review.

**At the earlier initial-runtime checkpoint, the control repository had two archived version DOIs**, not only the historical beta: `10.5281/zenodo.23166491` (beta) and `10.5281/zenodo.23176748` (October runtime), both under concept DOI `10.5281/zenodo.23166490`. This historical pair extends the earlier beta-only explanatory example; it is not the current release count. The consolidated [exact-version citation table and evidence choices](CITATION.md) retain the later archives and separate identity, bytes and discovery claims.

The older `identifiers.yaml` `recorded_date=2026-10-07` and `rrid.public_indexing_state=pending` describe that **dated** state. The [October 10 reconciliation](../history/documentation/scholarly-reviews/infrastructure-review-2026-10-10.md) separately verifies **public RRID search visibility**, while the exact indexing-event time, full curator-workflow status and ORCID ownership association are still unknown.

## Fixed-ten cross-repository release-identity closeout (2026-10-10)

The [ten-repository DOI and PR merge review](../history/documentation/scholarly-reviews/fixed-ten-release-identity-review-2026-10-10.md) traces all RS01–RS10 concept DOIs to their three archived Version DOIs, the dated 2026-10-10 one-file RELEASE_POLICY documentation fixes, exact merged PRs/main commits, and the distinction between successful configured workflows and unexecuted local checks. The ten software repositories were corrected **without** a new release, while this research-control repository remains separate from the ten-object corpus. This report does not reclassify any external institutional submission as merged or accepted.

## October 10 final repository-side documentary audit

[Final evidence-bounded closeout](../history/documentation/scholarly-reviews/closeout-review-2026-10-10.md) covers current source and institution-facing status, all ten **read-only** `RESEARCH_TEMPLATE.md` comparisons, the original-vs-independent October 10 Zenodo version records, and outstanding `UNKNOWN/NOT_EXECUTED` conditions. The historical beta example above remains valid for that beta only; the already published formal initial-runtime version DOI is **`10.5281/zenodo.23176748`**, distinct from the beta DOI, under the same concept. No new release or extra RS object is implied.

## Later October 10 OpenAlex–WorkflowHub author Works observation

The [independent author Works aggregation check](../history/diagnostics/2026-10-10/03-openalex-work-aggregation/README.md) directly retrieved **18 distinct Work/DOI associations** under OpenAlex Author `A5151904252`: ten fixed-software concept DOIs, one independent research-control software concept DOI, the OSF preregistration DOI, and six WorkflowHub **version** DOIs (two workflow identifiers, three OpenAlex-visible versions each). This improves current observability; it is not twelve additional research-software samples, evidence of scholarly impact, or an eligible prospective timepoint.

The same review retained unresolved **OpenAlex author-profile 16 vs 30 vs filtered Works list 18** count semantics and two separately registered WorkflowHub v4 DOI metadata records not returned by the bounded OpenAlex DOI query. The prior October 10 institution review remains a valid earlier point-in-time account; no historical count is overwritten.

## October 9 full-platform footprint → October 10 bounded reconciliation

[Cross-platform DOI and public-identity footprint update](../history/documentation/scholarly-reviews/identity-footprint-delta-2026-10-10.md) compares the researcher's historically sourced 2026-10-09 **50 known DOIs** with **three** new DOI metadata identities registered on 2026-10-10, producing **53 known DOI records**, *not* 53 independent research objects or a simultaneously rerun 53-DOI census. The [new-DOI registry field summary](../history/documentation/scholarly-reviews/identity-footprint-new-dois-2026-10-10.csv) retains creation/registration timestamps and the separate later retrieval window.

This dated comparison preserves source-provided earlier WorkflowHub, ORCID, OpenAIRE, Crossref, Semantic Scholar, Software Heritage, GitHub traffic and other platform outcomes **without misrepresenting them as fresh October 10 tests**. Later October 10 OpenAlex author Works **18** and the researcher's 23:54 Zenodo **1,933 fixed-ten / 74 separate audit-control** family views have their own independently checked evidence. The newly archived `v2026.10-evidence-reconciliation` Zenodo DOI `10.5281/zenodo.23284570` is a **third** version of the same control concept `10.5281/zenodo.23166490`; the older statement above about **two** archived versions is preserved as a prior point-in-time statement, not current cardinality. No RS11, OSF amendment or prospective start is inferred.

## October 12 control-repository-only audit

[October 12 bounded seven-platform control-only review](../history/documentation/scholarly-reviews/control-repository-review-2026-10-12.md) checks the **research-control repository only**, with current `CITATION.cff`/`codemeta.json` aligned to the already archived October 10 software release. The earlier **immutable tag's embedded older citation metadata** remains preserved; DataCite's concept DOI lists two `HasVersion` links while Zenodo lists three versions and the latest registered DOI has `IsVersionOf`.

This later independently queried surface returned the audit-control's new `10.5281/zenodo.23284570` DOI in **OpenAIRE (one exact-PID software result)** and **OpenAlex Work `W7221337741`**, while the author's filtered OpenAlex list contained **21** Works versus the prior October 10 list's 18. The two workflow v4 Works were also independently associated with the same public ORCID. SWH access challenge, ORCID structured-count gap, historical HTTP raw-byte limitation, and OpenAlex full-profile counter conflict remain explicitly unresolved. This is **diagnostic control-only research**, not RS11 or an eligible prospective observation.


## October 18 verified control release and attribution update

The fourth public control GitHub Release `v2026.10-evidence-integrity` was independently confirmed with new Zenodo **version DOI `10.5281/zenodo.23446162`** and unchanged concept `10.5281/zenodo.23166490`. Its **immutable tag embeds older October 10 CITATION/CodeMeta version fields**; later live `main` metadata correction is not an archive rewrite. See [postpublication reconciliation](../history/documentation/scholarly-reviews/release-identity-reconciliation-2026-10-18.md) and [updated citation guidance](CITATION.md).

The researcher's subsequent ORCID `Update ORCID work` action is documented separately for the old [Beta DOI](../history/diagnostics/2026-10-18/02-orcid-openaire-work-refresh/README.md): **one explicit successful authenticated confirmation**, plus user-reported actions across 11 links; DataCite Software and OpenAIRE Dataset source views have the same DOI. No proven OpenAIRE green-icon sync or new scholarly object is inferred.

## October 14 cross-infrastructure capture

[Morning institutional results](../history/diagnostics/2026-10-14/04-morning-facility-recheck/README.md) retain DataCite 60 findable identifiers, ORCID 15 groups / 72 summaries, OpenAlex query 26 vs profile 24, and ten-family DOI route convergence. Supplementary RSD, HAL, RRID, WorkflowHub, OSF and Internet Archive outcomes remain source-specific; historical states above are not overwritten

## October 14 evening new-release propagation

[Evening diagnostics and new-version evidence](../history/diagnostics/2026-10-14/06-evening-facility-recheck/README.md) preserve ten new public releases, 72 findable DOIs, 15 ORCID groups / 85 sources and 43 enumerated versions; user pages and independent captures remain separate

## October 15 morning diagnostic recheck

[Full morning record](../history/diagnostics/2026-10-15/01-morning-facility-recheck/README.md) retains 27 author-query Works, 84 ORCID source summaries, 72 DOI records and source-specific counter reconciliation; earlier captures remain dated

## October 18 independent archive-byte inspection

The [22:41–22:42 diagnostic](../history/diagnostics/2026-10-18/03-independent-research-verification/README.md) adds locally recomputed ZIP digests and extracted root Citation/CodeMeta version fields. It verifies the older embedded metadata in the October 18 control ZIP and the separate corrected live-main metadata without rewriting the earlier postpublication report or immutable tag.
