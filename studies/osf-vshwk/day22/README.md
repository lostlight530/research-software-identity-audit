# Day 22 — 2026-12-15 Pacific · Study 2

Formal research observation start: Pacific Day 0 (2026-11-23)

## Research status and scope

Bounded OSF and WorkflowHub trigger surveillance plus retained-index replay, not a manifest-v1 Cycle.

## Results and comparison

Both inspected WorkflowHub lineages still show v9 as latest. Retained ledger replay: 26 Cycles, 572 known rows; 36 complete, 385 partial, 151 errors. No Cycle initiated. The latest retained Day 21 ledger reconciles exactly, including relationship counts: 98 direct, 77 found-unverified, 384 unresolved, 13 not assessed. Unknown historical attempts remain excluded, not zero.

## Evidence and provenance

[Machine summary](summary.json) · [Evidence index](evidence/README.md)

The OSF revision list showed two public rows and no next page; the latest approved response was `6afdcc7108de91a0f0cefd6c`. The two WorkflowHub version links and the exact 26 retained index references are in the [trigger review](evidence/trigger-review.json).

## Limitations and disposition

Public browser-rendered signals only. The web extraction path did not retrieve the same OSF list or versioned WorkflowHub pages; the browser did. No fresh 22-endpoint acquisition, exact per-request clocks for the browser preflight, source execution proof or conclusion about unqueried events.

中文：只完成触发预检及保留账本复算，不新增 Cycle，不将未查范围视为零
