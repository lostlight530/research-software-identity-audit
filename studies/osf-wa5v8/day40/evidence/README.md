# Day 40 — retained evidence

## Retained records

- [studies/osf-wa5v8/day40/evidence/2027-01-02/01-bounded-release-recheck/batch-01.jsonl](2027-01-02/01-bounded-release-recheck/batch-01.jsonl) — `334f73b228d2779f85c247ae3319845f5d55cc41`
- [studies/osf-wa5v8/day40/evidence/2027-01-02/01-bounded-release-recheck/README.md](2027-01-02/01-bounded-release-recheck/README.md) — `0b7cf714cf2b74427847beaa8812603d6c9643b3`
- [studies/osf-wa5v8/day40/evidence/2027-01-02/02-bounded-infrastructure-recheck/batch-01.jsonl](2027-01-02/02-bounded-infrastructure-recheck/batch-01.jsonl) — `cad9620994a37dc51e0c9e7aa6a065200c90b4a9`
- [studies/osf-wa5v8/day40/evidence/2027-01-02/02-bounded-infrastructure-recheck/README.md](2027-01-02/02-bounded-infrastructure-recheck/README.md) — `0f535495d0651168ce4a797ca74a0f5a906bc98c`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/01-bounded-release-recheck/precollection-declaration.json](../monitoring/2027-01-02/01-bounded-release-recheck/precollection-declaration.json) — `7e26847e0ce7981c333859c4c64d76045d7d1918`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/01-bounded-release-recheck/README.md](../monitoring/2027-01-02/01-bounded-release-recheck/README.md) — `c56484b3478947916bdacfcb33903826f185d5f0`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/01-bounded-release-recheck/record.json](../monitoring/2027-01-02/01-bounded-release-recheck/record.json) — `89b3435d9329257336b997e2e55107958054802b`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/02-bounded-infrastructure-recheck/precollection-declaration.json](../monitoring/2027-01-02/02-bounded-infrastructure-recheck/precollection-declaration.json) — `c041c40382d3cba17a6d6c13d4d5b940226c4231`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/02-bounded-infrastructure-recheck/README.md](../monitoring/2027-01-02/02-bounded-infrastructure-recheck/README.md) — `1f6465d6b520272333691da23c9ed0e02cea28fa`
- [studies/osf-wa5v8/day40/monitoring/2027-01-02/02-bounded-infrastructure-recheck/record.json](../monitoring/2027-01-02/02-bounded-infrastructure-recheck/record.json) — `96f8a7347d99a1da5a517260b205e3525fbf4bcf`
- [studies/osf-wa5v8/day40/monitoring/README.md](../monitoring/README.md) — `0ee94e778e97fe34b4818e02e9ae8d08fd0d162b`

## Scope and limitations

GitHub connector origin HTTP status, headers and bytes are not observed; Release lists use selected five-field projections, pagination completeness unknown. Direct HTTP authority selected fields only. The administrative patrol records response status, selected headers and up to 16 KiB per response, without retained provider bodies. One attempt per queried locator, no retries or substitutions; six declared GitHub requests not queried after observed rate exhaustion. Transport failures and nonqueries do not establish absence or linkage. The first transport execution request was rejected before execution; a single retry produced the retained observations. No Zenodo/DataCite identity recheck beyond declared administrative locators.
