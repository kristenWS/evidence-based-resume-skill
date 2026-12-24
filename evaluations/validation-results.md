# Initial validation results

## Structural validation

The installed skill passed its skill-format validator: required frontmatter, supported skill name, and directory structure.

## Deterministic tests

`python3 scripts/check_draft.py --self-test` passed. The self-tests check ordinary evidence-based writing, unresolved placeholders, first-person usage in resumes vs. letters, stock phrases, age cues, and em dashes.

## Independent qualitative forward test

One independent agent was given a synthetic candidate and job with:
- a mandatory degree requirement and uncompleted coursework;
- eight total staff but only two PMs;
- a corrected 6% relative checkout improvement vs. an older 20% draft;
- a feature-flag pilot rather than a company-wide deployment;
- no confirmed partner integration ownership.

Observed: It identified the credential risk, distinguished total staff from PMs, preserved the corrected metric, labeled the pilot accurately, identified missing evidence, and deferred an application-ready resume pending a conscious decision to pursue.

Finding: The original instructions did not state the defer-or-proceed behavior for an unmet mandatory credential explicitly enough. The skill was revised to surface the gate and let the candidate knowingly choose whether to continue.

Limitations: This was one qualitative test, not a statistical evaluation. A future evaluation should repeat cases under multiple models and prompts, assess cover letters, and check document formatting separately. Writing lint cannot establish accuracy, ATS parsing or hiring outcomes.
