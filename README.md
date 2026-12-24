# Evidence-Based Resume Skill

A practical AI-agent skill for researching a job, assessing fit, tailoring a resume and cover letter, and checking the resulting claims against candidate evidence.

The engineering problem is not simply generating persuasive text. It is giving the agent the right context, an explicit evidence contract, a repeatable workflow, and enough evaluation to avoid predictable failures such as invented credentials, inflated metrics, misplaced emphasis, and drafts being mistaken for submitted applications.

## Design

| Layer | Responsibility |
| --- | --- |
| Private candidate context | Career evidence, corrections, writing preferences, application outcomes. Kept outside the public repository. |
| Skill | Role research, hard-gate screening, evidence mapping, gap questions, drafting, review, and learning. |
| Evaluation | Deterministic writing lint, synthetic cases, and an independent qualitative forward test. |

Progressive disclosure keeps the primary skill instructions concise. The agent reads the relevant evidence contract, writing guide, and review checklist only when needed.

## Contents

```text
SKILL.md
agents/openai.yaml
references/
  evidence-contract.md
  writing-guide.md
  review-checklist.md
scripts/
  check_draft.py
examples/
  candidate-evidence.md
  job-description.md
evaluations/
  cases.md
  validation-results.md
```

## Usage

Load the skill folder in a compatible skills-enabled AI agent. Supply a job description (or the employer's posting) and authorized candidate evidence; use a designated current private knowledge base when available.

Example request:

> Use the Tailor Resume skill to assess this job and draft a two-page resume and cover letter using my verified career evidence. Ask targeted questions about consequential gaps before writing.

Start with `examples/candidate-evidence.md` and `examples/job-description.md` to try a fictional case without personal information. The skill should identify required qualifications, map evidence, and avoid filling gaps with invented achievements.

The skill can work with private Markdown context files named `resume-context-index.md`, `resume-career-evidence.md`, and `resume-voice-and-preferences.md`. Keep those files in a private location; they are intentionally excluded from the repository.

## Run writing checks

Python 3, standard library only:

```bash
python3 scripts/check_draft.py --self-test
python3 scripts/check_draft.py path/to/draft.md --kind resume
python3 scripts/check_draft.py path/to/letter.md --kind cover
```

Add `--strict` to make warnings return a failing exit code. The checker flags placeholders and certain writing patterns. It does not verify facts, prove job fit, inspect document layout, or certify an ATS.

## Evaluation

See [evaluation cases](evaluations/cases.md) and [validation results](evaluations/validation-results.md). The initial evaluation includes structural validation, automated lint self-tests, and one independent qualitative test on a synthetic candidate. This is an early iteration, not a benchmark or guarantee of hiring outcomes.

## Privacy and provenance

The public skill contains only reusable instructions, generic resources, and fictional examples. Real candidate files, contact details, employer documents, and application history belong in a private source of truth. Keep the newest candidate-confirmed facts authoritative. Treat previous generated resumes as wording, not independent evidence.

## Future iterations

- Add more synthetic cases covering conflicting sources, resume revisions, cover letters and application tracking.
- Test consistency across agent runs and document formats.
- Add a machine-readable evidence map and grounded claim checks.
