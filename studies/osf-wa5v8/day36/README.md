# Day 36 — 2026-12-29 Pacific · Study 1

Formal research observation start: Pacific Day 0 (2026-11-23)

## Research status and scope

Independent fixed-ten Release diagnostic plus separately declared administrative patrol.

## Results and comparison

Ten bounded Release lists returned 100 visible distinct IDs; all 10 ordered five-field projections match Day35. No applicable Schedule and zero prospective cells. Independently declared patrol: 45 rows / 42 URLs, 6 partial and 39 extractor errors; live OSF revision freshness and current provider counters remain unknown.

## Evidence and provenance

[Machine summary](summary.json) · [Evidence index](evidence/README.md) · [Monitoring index](monitoring/README.md)

Release UTC 2026-12-29T08:34:00.238Z — 2026-12-29T08:34:02.937Z; patrol UTC 2026-12-29T08:34:12.705Z — 2026-12-29T08:34:22.309Z.

## Limitations and disposition

No provider raw bytes, complete pagination or direct provider HTTP status; no global absence or current OSF revision freshness. Separate declarations, denominators and acquisition windows retained.

### Second independent recheck — Pacific 2026-12-29 / Shanghai 2026-12-30

10/10 Release lists HTTP 200, 10/10 no next-page link, 100 distinct IDs; all ten complete ordered five-field projections match the earlier Day36 bounded projection. Both exact OSF list/detail requests 200; retained approved response unchanged, no next page. 45 declared locator rows / 42 distinct URLs: 34 HTTP 200 (28 JSON, 6 other representations), 3 HTTP 403, 3 HTTP 404, 2 HTTP 405, 2 HTTP 503 and 1 timeout. OpenAlex RS01 lookup returned canonical DOI 10.5281/zenodo.22790907, not the requested 10.5281/zenodo.24683532; not an exact version DOI match.

Direct HTTP retrieval and selected public fields only; full response bodies were obtained temporarily for this diagnostic, not included in the repository. HTTP 200 does not establish semantic completeness, relationship verification, or adoption. No substitute requests or retries; no new prospective observation.

[Receipt 1](monitoring/2026-12-29/03-bounded-release-recheck/record.json) · [Receipt 2](monitoring/2026-12-29/04-bounded-infrastructure-recheck/record.json)
