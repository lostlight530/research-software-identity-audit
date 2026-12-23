# Day 29 — 2026-12-22 · Study 2

## Research status and scope

Formal research observation start: Pacific Day 0 (2026-11-23)

Two independently initiated full-scope Project 490 Cycles, both 2332 v9 and 2334 v9 across eight layers, on the same Pacific reporting day.

## Results and comparison

Earlier Cycle 01 (2026-12-22 UTC):

22/22 exact manifest endpoint attempts: ENDPOINT_ERROR=6, RESPONSE_COMPLETE=14, RESPONSE_PARTIAL=2. Relationships: RECORD_FOUND_LINK_UNVERIFIED=6, UNRESOLVED=6, VERIFIED_DIRECT_LINK=10. Both source workflow lists retained actual scheduled run metadata; no WorkflowHub v9 execution link established. Full replay: 32 canonical cycles / 704 known primary rows.

Repeat Cycle 02 (2026-12-23 UTC):

22/22 exact manifest endpoint attempts: ENDPOINT_ERROR=4, RESPONSE_COMPLETE=14, RESPONSE_PARTIAL=4. Relationships: RECORD_FOUND_LINK_UNVERIFIED=8, UNRESOLVED=4, VERIFIED_DIRECT_LINK=10. Both Software Heritage exact visit endpoints returned HTTP 200 with retained origins and snapshots after the previous 503 responses; registered workflow version linkage remains unverified. GitHub source heads advanced while both workflow definition blob SHAs match prior read; latest source workflow run IDs 51223419633 and 51222230217 are execution records, not independent WorkflowHub v9 execution. Full replay: 33 canonical Cycles / 726 known primary rows.

Day 28 browser projection vs Day 29 direct HTTPS selected fields; full replay of canonical indexes; no provider transition inferred solely from transport difference. The second cycle uses the same exact locators and direct HTTPS; returned Software Heritage visit records are not independent workflow execution.

## Evidence and provenance

Separate event windows are preserved in the owning records. Envelope UTC 2026-12-22T08:36:22.086Z — 2026-12-23T07:26:05.209Z, Asia/Shanghai 2026-12-22T16:36:22.086000+08:00 — 2026-12-23T15:26:05.209000+08:00. Source snapshot `0ab2ebbc60fb080ae5592377cdfd0b6a51c34b7f`. [Machine summary](summary.json) · [Evidence index](evidence/README.md) · [Prior day](../day28/README.md)

## Limitations and disposition

Direct HTTPS selected source fields and HTML projections, not retained provider-origin HTTP bodies. HTTP errors are not global absence. OpenAlex DOI-matched Works are typed other, not proof of software-specific discovery. Relationship links are endpoint-level, not independent case samples. No external changes, retries or artifact downloads. Record-condition flags remain not assessed. Repeated independently documented Cycle is not a separate project sample; source Actions run identities do not establish registered-version execution.
