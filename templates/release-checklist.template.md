# Scholarly release checklist

Use this checklist only for an actual authorized GitHub/Zenodo release. Separate prepublication checks from postpublication readback; routine maintenance alone does not require a release.

## Identity

- [ ] Release tag and title are final.
- [ ] The tag points to the intended commit.
- [ ] `CITATION.cff` reflects the release version and release DOI when known.
- [ ] `codemeta.json` reflects the intended software identity.
- [ ] `.zenodo.json` creator metadata includes the correct ORCID.
- [ ] Both OSF Project–Registration pairs, Zenodo concept and exact-version DOIs remain distinct.
- [ ] The repository remains explicitly outside the fixed ten-object study corpus.

## Contract

- [ ] No README, schema, or tooling change silently rewrites the frozen OSF preregistration.
- [ ] Operational specifications are labeled as operational specifications.
- [ ] Substantive post-registration changes are recorded in `AMENDMENTS.md`.
- [ ] Execution departures are recorded in `DEVIATIONS.md`.
- [ ] Exploratory/post hoc work is labeled.

## Data and evidence

- [ ] Study 1 prospective observations, if included, follow an eligible release trigger and applicable predeclared schedule; planned object-layer units are accounted for.
- [ ] Study 2 cycles, if included, follow their own declared event/review trigger and versioned manifest; primary attempts and explicit non-attempts are accounted for, separately from Study 1.
- [ ] Missing/rate-limited/unresolved/partial/failed states remain in the record.
- [ ] Evidence references resolve to retained or externally persistent evidence; historical commit/path/blob pins are reachable and verified in actual CI.
- [ ] Historical evidence is not replaced by current live state.
- [ ] No secrets, credentials, private material, or redistribution-restricted evidence is included.

## Analysis

- [ ] Derived outputs trace back to raw observations and evidence.
- [ ] No missing values are silently imputed.
- [ ] No unsupported absence claim is introduced.
- [ ] Preregistered and exploratory analyses remain distinguishable.
- [ ] Conclusions remain bounded to the observed corpus and infrastructure contracts.

## Postpublication archival verification

- [ ] GitHub release notes state what is and is not included.
- [ ] Zenodo ingest has completed.
- [ ] Version-specific DOI is recorded after minting.
- [ ] Concept DOI remains the stable all-versions citation surface.
- [ ] `scholarly/identifiers.yaml` is updated when DOI state changes.
- [ ] Any OSF project resource update is separately authorized and actually verified; mark not applicable or not executed otherwise.
