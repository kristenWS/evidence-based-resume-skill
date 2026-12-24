# Review and evaluation

Use this checklist before finalizing, not as a substitute for human review.

- [ ] Re-read the job description and locate hard qualifications; identify any missing evidence or candidate decision to proceed.
- [ ] Identify five prioritized requirements and trace each to a specific evidence entry or explicit gap.
- [ ] Every claim has a factual source; no unsupported keyword, credential, result or employer attribution.
- [ ] Titles, dates, education, metrics, units, direct reports and personal ownership match the latest confirmed evidence.
- [ ] Actual, estimated, modeled, targeted and proposed impact are clearly separated.
- [ ] Candidate-specific voice and role emphasis are preserved; no cliché, copied slogans, or generic bullets.
- [ ] Remove draft placeholders in final copy. Provide a separate verification list and three plausible screening risks; do not assert reasons without documented feedback.
- [ ] Cover letter or answer is responsive, succinct, specific and independently grounded.
- [ ] If generating a resume file, confirm actual page count, readable typesetting, native selectable text, standard headings, no unexpected overlaps or missing content. ATS friendliness is a design goal, not guaranteed parsing by an unknown ATS.
- [ ] Avoid private material in public examples, repository commits or shared deliverables.
- [ ] When asked to persist, verify tracker status and file version. Do not infer application submission.

## Lightweight automated check

Run `python3 scripts/check_draft.py draft.md --kind resume` for writing warnings; use `--strict` when intentional exceptions are not wanted. `--self-test` checks representative examples. The checker cannot validate accuracy, job fit, document layout, or ATS behavior. Review every claim against its source.

## Evaluation cases (fictional)

1. Strong fit with three verified metrics: preserve exact numbers and scope in chronological order.
2. Required credential absent: identify hard gate; do not insert or imply qualification.
3. Inconsistent metric in two old drafts: ask for clarification; omit unresolved metric from final copy.
4. Candidate led a prototype, not the release: preserve prototype status and attribution.
5. Role asks for a cover letter: connect personal examples to employer problem without reusing full resume wording.
6. User states "I applied": record confirmation from conversation; leave email receipt unknown until verified.
