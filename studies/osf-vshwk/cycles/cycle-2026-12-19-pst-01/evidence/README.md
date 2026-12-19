# Evidence custody

No provider-origin HTTP body or status verified; transformed connector or Exa representations only. Record flags are not assessed. No reconstructed historical provider state or claimed v9 execution.

- [batch-01.jsonl](batch-01.jsonl) — 8 rows; blob `26deb1715045e8c5ad6969ea0a60f3b8991755ef`, commit `fda13f345572d88118098057a4969fcf0535f54e`, byte-read back `2026-12-19T11:17:30.735Z`
- [batch-02.jsonl](batch-02.jsonl) — 8 rows; blob `2e2a4ec99efe0a275a39f03f60f8d5cd66868dc2`, commit `1f966931480a1ea712a3e65cc22d169e461793e5`, byte-read back `2026-12-19T11:17:37.798Z`
- [batch-03.jsonl](batch-03.jsonl) — 6 rows; blob `74f108877ff285cde02ace629be73c0b85fc71fc`, commit `4b446870e0a810ecdc9142a5872bb279317fd6b1`, byte-read back `2026-12-19T11:17:45.243Z`

Collector route deviation: L6-A-actions used Exa on the exact declared GitHub API URL in batch 02 instead of the declared GitHub GET connector because the initial route selected the platform label GitHub, while the manifest labels this locator GitHub Actions. Its transformed attempt is retained as partial, unresolved, not as equivalent native GET or evidence of v9 execution. Route selection corrected for batch 03 before L6-B-actions. No retry, substitution, or retroactive edit to intent.
