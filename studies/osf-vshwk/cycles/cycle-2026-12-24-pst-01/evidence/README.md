# Retained source-evidence checkpoints

Four bounded batches, exact remote blob readback before next batch; selected fields and error receipts only. No primary retries or fallback. Original workflow YAML connector representation not retained after local parser exception.

- [Batch 01](batch-01.jsonl): 6 rows, commit `c182ba8698092e652f4ca697d1ef42128ffc18a0`, blob `d1a4da797255bf09e4fa532c0f2285ce84e86dea`, read back 2026-12-24T14:33:26.003Z
- [Batch 02](batch-02.jsonl): 6 rows, commit `ec56c0d8d6a6ceff3da6fd9f685120e63882f003`, blob `509b76b4cbcb8cf95d36aa1dd757bf774fb2f0ab`, read back 2026-12-24T14:34:28.566Z
- [Batch 03](batch-03.jsonl): 5 rows, commit `b5cd43c14b7da95e8a6eedfcb045a3a2fafda5a3`, blob `50b31688d65bf64db99ae262fd19986494cd1d9c`, read back 2026-12-24T14:35:21.114Z
- [Batch 04](batch-04.jsonl): 5 rows, commit `0aa0833e79f348eeaf5570fbede823e1c819c6e9`, blob `51aebf918af35bdd17abff397c2d124ac7227518`, read back 2026-12-24T14:36:07.297Z

These are selected public-field and failure representations, not provider-origin HTTP bodies.
