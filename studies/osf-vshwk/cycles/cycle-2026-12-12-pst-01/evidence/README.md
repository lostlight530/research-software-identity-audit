# Cycle evidence index

## Retained records

Three bounded batches cover all 22 manifest v1 endpoints exactly once. The canonical endpoint outcome index retains exact locator, retrieval state, relationship state, source projection or tool-layer failure, and the Git blob identity of each source batch.

- [Batch 01](batch-01.jsonl) — 8 rows, blob `59f19deb5528dc40e9a886e38fb4674c9de60c83`
- [Batch 02](batch-02.jsonl) — 8 rows, blob `0a54b7f153e970b8976264f509aba9954758ba1d`
- [Batch 03](batch-03.jsonl) — 6 rows, blob `6bf55114b24206b8f08360d1d1817eee2f5cdffd`

## Scope and limitations

Provider-origin HTTP status and response-body custody were not authenticated or retained for browser Internal Error and connector-rejected endpoints. A connector/tool error is not a provider-origin HTTP response and is not global absence. No retries or locator substitutions were made.

The three batches were first retained together in commit `efc762b5c93c1f9697b058640ed04c6a4bd0cd20`; separate intermediate checkpoint commits and before-next-batch readbacks are not evidenced. This is recorded as a process deviation, not repaired retrospectively.

Per-endpoint start/end clocks were not retained in the endpoint index. The cycle-level first-request timestamp is preserved separately, and the overall capture end remains unknown.
