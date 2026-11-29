# Independent full-scope review — cycle 2026-11-28 PST 02

Disposition: CYCLE_ATTEMPTS_CLOSED_WITH_UNRESOLVED_RESULTS. Owner-requested review, separate from cycle 01; no new task-day label inferred. Authority 6afdcc7108de91a0f0cefd6c; manifest v1; case Project 490, A 2332 v9 and B 2334 v9. Authority list/detail extracted Nov26/22 respectively, not live census.

Intent b11f293b5e3f338bcf064dd6bb8ef00801c0b24e; acquisition UTC 2026-11-29T02:32:15.589Z – 2026-11-29T02:33:23.981Z (Asia/Shanghai 2026-11-29T10:32:15.589+08:00 – 2026-11-29T10:33:23.981+08:00). Three verified checkpoints, 6+8+8 receipts. 22 endpoints accounted, 2 complete, 16 partial, 4 errors; {"VERIFIED_DIRECT_LINK":2,"UNRESOLVED":15,"RECORD_FOUND_LINK_UNVERIFIED":5}. Eight project-layer and sixteen nested lineage-layer bundles; not independent samples.

| Layer | Retrieval states | Relationship states |
| --- | --- | --- |
| L1_source_repository | {"RESPONSE_COMPLETE":2,"RESPONSE_PARTIAL":2} | {"VERIFIED_DIRECT_LINK":2,"UNRESOLVED":2} |
| L6_testing_monitoring_execution | {"ENDPOINT_ERROR":2} | {"UNRESOLVED":2} |
| L2_workflow_registry | {"RESPONSE_PARTIAL":3} | {"RECORD_FOUND_LINK_UNVERIFIED":2,"UNRESOLVED":1} |
| L3_archival_repository | {"ENDPOINT_ERROR":2} | {"UNRESOLVED":2} |
| L4_identifier_registration_resolution | {"RESPONSE_PARTIAL":4} | {"UNRESOLVED":4} |
| L5_source_preservation | {"RESPONSE_PARTIAL":2} | {"UNRESOLVED":2} |
| L7_researcher_attribution | {"RESPONSE_PARTIAL":1} | {"RECORD_FOUND_LINK_UNVERIFIED":1} |
| L8_discovery_aggregation | {"RESPONSE_PARTIAL":4} | {"UNRESOLVED":2,"RECORD_FOUND_LINK_UNVERIFIED":2} |

A and B source HEADs verified; workflow definition excerpts lack blob identity. Exact Actions locators rejected, not evidence of execution failure. Version extracts contain focal DOI but exact full links not independently verified. Shared Project 490 excerpt insufficient for both memberships. Zenodo errors not global absence. DataCite DOI extracts and resolver landing representations retained; B landing excerpt includes historical-generation description, exact redirect chain and version mapping unresolved. SWH examples are not visit records. ORCID focal DOI literals only, group/source unknown. OpenAIRE DOI-scoped zero in Nov25 extracts, OpenAlex exact DOI/Work tokens in Nov25 extracts; no current origin claim. Condition flags not serialized, not zero. No external mutations or correction to frozen contract. No causal inference. Compare with cycle 01: retrieval counts unchanged, relationship classification is conservative, not comparable as provider transition. Next priority origin records, redirect chain and execution artifact identity.

[Intent](precollection-intent.json) · [Index](endpoint-outcome-index.jsonl) · [Summary](cycle-summary.json) · [Evidence](evidence/README.md)

## Supplementary follow-up (not primary attempts)

[Execution and pinned workflow identities](evidence/supplementary-execution.jsonl), [jobs and artifacts](evidence/supplementary-run-jobs-artifacts.jsonl), [authority history and pair metadata](evidence/authority-review.jsonl). Both scheduled runs 46104260675 and 46103709507 match cycle 01's latest focal runs within the bounded 30-run lists. Each returned two successful jobs and one unexpired artifact metadata record; declared digests not independently computed. Both executed workflow blobs equal the current pinned main workflow blobs but differ from the registered historical source workflow blobs. No historical v9 execution equivalence or new run inferred. Primary locator errors remain unchanged. Earlier authority extracts are not a live revision census.
