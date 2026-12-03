# Day 0–9 retained-record integrity review — 2026-12-03

This is an offline repository-record review of [the original main snapshot](https://github.com/lostlight530/research-software-identity-audit/commit/a09fc04990c1ef01ef6229c9db05e56646544d77). It neither performs new source acquisition nor replaces the ten existing daily workspaces or thirteen canonical cycles.

## Results and evidence

- [Cycle accounting](cycle-accounting.json): thirteen retained attempt-closed cycles, 286 known primary endpoint rows (30 complete / 197 partial / 59 error). Day 1 custody gap and Day 3 blocked capture retain unknown attempt counts; the Day 6 scoped gate added zero primary attempts. The known denominator is not a sample size.
- [Primary ledger replay](ledger-replay.json): 44 primary ledger files; 286/286 exact endpoint identities/URLs and UTC clock pairs matched, with 88 explicit line pointers checked. No structural mismatch in the tested fields. The 37 raw-to-normalized label differences are retained as source/derivation distinctions, not silently reclassified.
- [Canonical summary audit](canonical-summary-audit.json): thirteen cycle summaries and all eight layer counts matched their normalized indexes; all retained sixteen nested bundles. Three had missing shared-candidate references.
- [Daily custody audit](daily-custody-audit.json): all ten original daily packages; 165 inventory reference occurrences and 520 structured source reference occurrences (503 current / 17 pinned) at the reviewed snapshot. Counts are not unique evidence files. All 520 matched.

## In-place derived correction

The [correction record](../../cycles/corrections/nested-shared-attribution-reference-reconciliation-2026-12-03.json) preserves the six original missing references and original summary versions at the reviewed commit. Day 7 cycle 01, Day 8 cycle 01 and Day 9 cycle 01 now reference the one shared ORCID endpoint from both L7 bundles in the original canonical derived summaries; their daily summaries and evidence indexes are synchronized. Prior presentation versions are pinned. The original primary receipts, endpoint indexes, intents, observations and scientific labels remain unchanged.

The existing daily-package advisory checker now checks manifest-v1 nested endpoint membership (including both shared scopes), with a synthetic regression test. This is a presentation/reference integrity check, not a scientific eligibility rule. The original day reports are the operational entrypoints; this review only preserves audit provenance.

## Comparison boundary and remaining limitations

The shift to conservative literal-evidence relationship classification at Day 5 cycle 02 makes direct-link counts non-comparable as a provider-state transition. The Day 3 cycle 03 and Day 7 cycle 02 parser errors are collector errors; later representation-aware handling is not provider improvement. ORCID attribution remains unresolved or candidate-only according to each original endpoint row. Archived workflow-to-version relationships, live redirect chains, provider-origin response bytes and independent execution artifact-byte/digest checks remain limited or unresolved. No new sample, observation, inferred absence, historical backfill, or change to manifest v1, registered scope or Study 1 is claimed.
