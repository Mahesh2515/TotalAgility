# Test results

The test set is in `evals/` at the top of this repository: 20 cases, 105 assertions. The first
ten cases also have a baseline without the skill.

| Run | Date | Model | Cases 1 to 10 (47 assertions) | All 20 cases (105 assertions) |
|---|---|---|---|---|
| Without the skill, no documentation, no tools | 2 December 2026 | Claude Sonnet | 7 passed (15%) | not run |
| With the skill folder readable, no internet | 2 December 2026 | Claude Sonnet | 47 passed (100%) | 102 passed (97%) |

Details of the with-skill run are in `with-skill-2026-12-02.md`; the answers are in
`answers-with-skill-2026-12-02/`.

## What the with-skill run shows

- No statement contradicted the references.
- Eight names in the answers do not occur in the references. Six are commands of this skill's
  own helper script, used as if the reader knew them. Two are object members in one
  Transformation Designer script answer, which the answer itself marks as assumptions.
- The three failed assertions are missing clauses, not wrong facts: the answer gives the right
  route but leaves out why the user's own setup would not work.
- Answers are long (about 8,500 characters on average) and often mention the skill's files or
  "the notes", which the reader has never seen.

## Limits of these numbers

- One model, one run per case. It shows direction; it is not a benchmark.
- An earlier with-skill run on the same day is not reported: the answer key was inside the
  installed skill folder, so the agents under test could have read it. The key now lives
  outside the skill folder and the ZIP, and the run above was repeated from a clean install.
- After this run the answering rules in `SKILL.md` were tightened (no skill file names in
  answers, shorter answers, no guessed member names). That change has not been re-tested.
- Not tested at all: GitHub Copilot in VS Code, Windows.
