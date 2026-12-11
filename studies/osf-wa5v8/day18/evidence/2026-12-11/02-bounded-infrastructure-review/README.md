# Day 18 bounded infrastructure evidence — 2026-12-11 Pacific

[Owning monitoring record](../../../monitoring/2026-12-11/02-bounded-infrastructure-review/README.md) and its [precollection declaration](../../../monitoring/2026-12-11/02-bounded-infrastructure-review/precollection-declaration.json). Batches were separately committed and exactly read back before the next batch. Each row keeps its own actual clocks and bounded transport outcome.

| Evidence batch | Rows | Durable checkpoint |
| --- | ---: | --- |
| [batch-01.jsonl](batch-01.jsonl) | 8 | [77996fd6e4](https://github.com/lostlight530/research-software-identity-audit/commit/77996fd6e4a7227ac1d9a96bab0b0b32c3343f05) |
| [batch-02.jsonl](batch-02.jsonl) | 8 | [d1c44de3ea](https://github.com/lostlight530/research-software-identity-audit/commit/d1c44de3ea7f5262a289ef3936d9c6c3081b4656) |
| [batch-03.jsonl](batch-03.jsonl) | 8 | [6b19d20617](https://github.com/lostlight530/research-software-identity-audit/commit/6b19d20617d6fc7a544b701879a1386d6ef3c242) |
| [batch-04.jsonl](batch-04.jsonl) | 8 | [824570376b](https://github.com/lostlight530/research-software-identity-audit/commit/824570376bf19e1d1059ec2dfd4f925c68e7a13b) |
| [batch-05.jsonl](batch-05.jsonl) | 8 | [eb2d2e42e6](https://github.com/lostlight530/research-software-identity-audit/commit/eb2d2e42e619d0dce79b06b54fa5cf929b4f45e4) |
| [batch-06.jsonl](batch-06.jsonl) | 5 | [910a28aea3](https://github.com/lostlight530/research-software-identity-audit/commit/910a28aea300548220e2909c6fdbbafb134f5f8f) |

Selected metadata is not a raw HTTP-body archive. The six JSONL batches are custody evidence for this monitoring review only.
