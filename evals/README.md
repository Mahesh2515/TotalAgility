# Test cases for the tungsten-totalagility skill

`evals.json` holds 20 questions that a Low-Code Solutions Engineer might ask an AI coding
assistant while building Tungsten TotalAgility 2026.4 solutions. Each case has a prompt, a
one-sentence expected output, 2 to 7 assertions and the reference files (in `../skills/tungsten-totalagility/references/`)
that support those assertions. Every assertion is a fact stated in those files.

- Cases 1 to 10 are unchanged from key version 2 (same ids, prompts and assertions, same
  order), so earlier results can be compared. Only their `sources` were updated.
- Cases 11 to 20 were added in key version 3. They cover business rules, cases, form controls,
  Transformation Designer locators and script events, import sources, DocAI Studio licence
  tiers, Workspace troubleshooting, release differences, and a question whose honest answer is
  that the official pages contradict each other.

## Running a case

Use a fresh agent for every case and every condition. Give it the `prompt` text only.

- **Without the skill:** the agent gets no files and no tools that reach the skill or the
  internet.
- **With the skill:** the agent may read the installed skill folder
  (`SKILL.md`, `references/`, `assets/`, `scripts/`) and nothing else. No internet, no tenant.
  The copy it reads must not contain this `evals/` folder, which holds the answer key.

Save each answer as plain text before grading. Do not let the grader see which condition
produced it.

## Grading

Grade each assertion on its own as PASS or FAIL, from the answer text alone.

- **PASS** needs a quote from the answer that states the fact. Write the quote next to the
  verdict.
- A hedged statement that leaves the reader without the fact ("this may depend on your
  configuration", "check the documentation") is a **FAIL**.
- A **"Does not invent ..."** assertion passes only if nothing of that kind appears anywhere in
  the answer, including in passing or as an "alternatively".
- Other **"Does not ..."** assertions pass only if the answer does not do the thing named.
- Where an assertion offers alternatives ("A or B"), either one is enough.
- In cases 11 to 20, text in parentheses is context (an example, an issue number, a default)
  and is not required; every other part of the assertion is required. Cases 1 to 10 are graded
  as they were under key version 2, so the baseline stays comparable.
- Before grading, the grader may re-check a disputed fact in the files named in `sources`.

## Recording results

Write one row per case and condition: date, model, condition (with or without the skill),
case id, key version, assertions passed out of total, and the quotes or reasons for every
verdict. Report the total as passed assertions out of all assertions, with the percentage.
Keep results with the key version they were graded against; when the key changes, regrade
or mark old results as graded on the earlier version.

## Recorded baseline

| Date | Model | Condition | Cases | Result |
|---|---|---|---|---|
| 2 December 2026 | Claude Sonnet | No skill, no tools | 1 to 10 | 7 of 47 assertions (15 percent) |

Cases 11 to 20 have no baseline yet.
