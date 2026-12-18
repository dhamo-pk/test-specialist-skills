---
name: pr-quality-review
description: Review a pull request from a quality angle by mapping changed behavior to tests, finding missing negative and edge cases, judging test quality, flagging risky areas and selecting regression, then giving a verdict with blocking and non-blocking findings. Use when asked to review a PR for testability, test coverage or release risk.
---

# PR Quality Review

Workflow that returns a verdict on whether a change is adequately verified, with each finding tied to a file or behavior.

## When to use

- A PR changes behavior and you must judge whether the tests are enough.
- A reviewer asks "what could this break?"
- Deciding which regression suites to run for a change.

Not for: auditing a whole test suite (`test-suite-review`), picking regression sets without a PR (`regression-test-selection`), or reviewing code written by an AI tool for hallucinated APIs (`ai-generated-code-review`).

## Inputs to gather

- PR diff, description, linked ticket or acceptance criteria, CI result.
- Test diff and the coverage report for changed lines, if available.
- If the intent is unclear or the ticket is missing, state `Assumption:` with your reading of the intent and flag it as a question for the author.

## Workflow

1. Restate the intent in two sentences from the description and diff. If the diff does something the description does not say, list it as an undeclared change.
2. Build the behavior map: for each changed behavior or branch, list the test that exercises it (file and test name) or `No test`. Use `git diff --stat` and `git diff -U0` to find changed functions.
3. Check negative and edge coverage for each changed input: empty, null, boundary, invalid type, duplicate, permission denied, timeout or downstream failure. Each missing case is a finding.
4. Judge test quality using the criteria in [references/review-checklist.md](references/review-checklist.md): assertion strength, no sleeps, isolated data, no over-mocking of the unit under test, name says the behavior.
5. Flag risky areas and raise the bar for them: schema migrations, authentication and authorisation, money, concurrency, configuration and feature flags, serialisation formats, public API changes, dependency upgrades.
6. Run a mutation thought test on the main branch of logic: change one operator or condition; would any test fail? If not, the test is weak at that line.
7. Select regression: neighbouring modules, callers of changed public functions (`grep -rn "<symbol>"`), and suites touching the same data. Name the suites, and use `regression-test-selection` rules for anything beyond a handful.
8. Classify every finding as Blocking (a wrong or unsafe behavior can ship undetected) or Non-blocking (improvement). Limit blocking items to those with a stated failure scenario.
9. Give the verdict: Approve, Approve with non-blocking comments, or Request changes.

## Output

```markdown
## PR quality review: <title / number>
**Verdict:** Approve | Approve with comments | Request changes
**Intent (my reading):** ...  **Undeclared changes:** ...

### Behavior to test map
| Changed behavior (file:line) | Test | Gap |
|---|---|---|

### Findings
| # | Blocking? | Location | Problem and failure scenario | Suggested test or fix |
|---|---|---|---|---|

### Risk areas touched
### Regression to run
### Questions for the author
```

## Quality checks

- [ ] Every changed behavior appears in the map with a test or `No test`.
- [ ] Each blocking finding includes a concrete failure scenario.
- [ ] Negative cases were considered for every changed input.
- [ ] Risky areas are named or explicitly stated as not touched.
- [ ] Regression suites are named, not "run everything".
- [ ] Comments criticise code and tests, never the author.

## Pitfalls

- Trusting a coverage percentage: a line can be executed with no assertion.
- Blocking on style: keep style notes non-blocking.
- Ignoring the test diff: tests that were deleted or loosened in the PR are findings by default.

## References

- [references/review-checklist.md](references/review-checklist.md): open when judging test quality or reviewing a risky area.
