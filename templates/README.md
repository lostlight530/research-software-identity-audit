# Research templates

Both studies formally began research observation on Pacific Day 0 (2026-11-23). The preregistered prospective path is intended best-case alignment, not a prerequisite for formal research observation; actual evidence classes and inclusion rules remain distinct. Retain the fixed Day 0 start in daily presentations, but never treat it as a later cycle's acquisition clock or a schedule declaration. See [shared chronology](../studies/README.md#independent-study-runtime-and-prospective-eligibility).

This directory contains existing research-record aids. The observation, batch, schedule and correction envelopes, and the research-question fields of the analysis manifest, are tied to the established Study 1 contract and are not automatically valid for Study 2. Study 2 uses its own cycle and daily record templates. Shared location does not imply interchangeable schemas.

Templates are **not observations, evidence, amendments, deviations, or results**. They become study records only after they are copied into the appropriate operational directory, assigned real identifiers/timestamps, and completed with evidence.

## Study-specific daily workflow templates

- [`studies/osf-wa5v8/daily-research-template.md`](../studies/osf-wa5v8/daily-research-template.md) — Study 1 release-event eligibility gate, predeclared follow-up schedule, and 60 object-layer units per eligible scheduled timepoint
- [`studies/osf-vshwk/daily-research-template.md`](../studies/osf-vshwk/daily-research-template.md) — Study 2 trigger surveillance, documented cycle initiation, and the immutable 22-endpoint manifest

These are navigation and workflow templates only. They do not create a schedule, observation, timepoint, cycle, endpoint attempt, or prospective dataset record. The two protocols have different initiation rules and must not share one execution template.

## Template set

- `observation-record.template.json` — one software object × one infrastructure layer × one observation timepoint
- `evidence-record.template.yaml` — provenance-bearing evidence record linked to an observation
- `observation-batch.template.yaml` — completeness manifest for one scheduled observation point
- `schedule-declaration.template.yaml` — operational schedule declaration without inventing preregistered offsets
- `provenance-record.template.yaml` — lineage from source evidence to reported output
- `correction-event.template.yaml` — append-only correction/state-transition record
- `analysis-manifest.template.yaml` — preregistered or exploratory derived-analysis declaration
- `amendment.template.md` — substantive post-registration change
- `deviation.template.md` — execution departure from a declared procedure
- `release-checklist.template.md` — scholarly/reproducibility release gate

The Study 2 [cycle record template](../studies/osf-vshwk/cycles/record-template.md) owns its package shape. Shared amendment, deviation and release checklists identify the affected study or CONTROL; evidence/provenance aids do not override study-specific record schemas. Copy only the applicable template, replace all example values, and retain actual intent/receipt/source identities in the owning records rather than inventing fields in a frozen schema.

## Non-data rule

Nothing under `templates/` is part of the prospective dataset.

Automated analysis must read operational records from their designated directories, never from `templates/`.


## Shared daily presentation (not a scientific schema)

For either study, use the [daily package presentation format](../docs/record-path-conventions.md#daily-package-presentation-format-day-0-onward) after executing its own gate or review. The shared report/summary/evidence entrypoints do not replace either study's independent source records. Fresh closure uses `original_presentation: []`, `aligned_at_utc: null`, and the committed source snapshot as `source_commit`; a later reconciliation records real alignment time and superseded presentation pins. A blocked or gate-only day retains its actual supporting record instead of inventing an acquisition. Run `python -B tools/check_daily_packages.py` for advisory custody checks.
