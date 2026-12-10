---
name: Bug report
about: Report a reproducible defect in the current research runtime
title: "[Bug] "
labels: ""
assignees: ""
---

## Affected surface and revision

Identify the file, schema, tool, workflow, or documentation surface and the
commit SHA or `main` state you observed.

## Minimal reproduction

Provide the smallest reproducible sequence, input, record, or repository
condition.

## Expected result

Describe the observable result you expected.

## Actual result

Describe what occurred. Include sanitized logs or excerpts only when they
materially help.

## Research-contract impact

Identify Study 1 (5b329), Study 2 (VSHWK), or shared CONTROL. State whether the defect affects the applicable contract, not both by default:

- Study 1: fixed corpus, six-layer/seven-platform mapping, eligibility/schedule, baseline/prospective separation;
- Study 2: Project 490, paired lineages, eight-layer mapping, manifest/cycle accounting or relationship verification;
- shared CONTROL: evidence custody, validation, file ownership, or release/citation metadata.

## Evidence boundary

Separate direct observation from inference or unknown state. Identify provider response, connector refusal, collector/parser error or custody failure where evidence permits; a failed research outcome is not by itself a software or documentation defect.

## Historical impact

If a historical record is involved, explain whether it should be preserved with
a correction/reconciliation rather than silently rewritten.

## Security and privacy

Do not include credentials, private data, access tokens, cookies, private share
links, or exploit details. Use `SECURITY.md` for security-sensitive reports.
