---
name: ai-generated-code-review
description: Review code, tests or pull requests written by AI assistants - scope drift against the request, hallucinated APIs and packages, tests that mirror the implementation or cannot fail, silent behavior changes and security smells, by running the code rather than trusting it. Use when a PR or patch was produced with an AI assistant, or when AI-written tests all pass too easily.
---

# AI-generated code review

Verify the change does what was asked, only that, and that its tests would catch a bug. Run it; do not trust the description.

## When to use

- A diff, PR or test file came from an assistant or agent.
- Green CI on AI-written tests and you doubt it means anything.
- A large diff for a small request.

Not for: general PR gating of human changes (`pr-quality-review`), judging an existing suite's health (`test-suite-review`), security scans (`security-testing`).

## Inputs to gather

- The original request or ticket, verbatim.
- The diff (`git diff <base>...HEAD`) and the PR description.
- How to build and run tests locally; lockfile and dependency changes.

If the request is missing, write `Assumption: <inferred ask>` and review against it, flagging that scope cannot be fully judged.

## Workflow

1. **Scope check.** List files changed and map each to a sentence of the request. Flag unmapped files, renamed or reformatted unrelated code, deleted tests, changed config or CI, and new dependencies. Rule: more than 20% of changed lines unrelated to the ask means ask for a split.
2. **Dependencies and APIs exist.** For every new import or package: confirm it exists at that exact name on the registry (`npm view <pkg>`, `pip index versions <pkg>`), check publish date and downloads for typosquats, then confirm each called function or option exists in the installed version (`python -c "import x; help(x.fn)"`, type-check, or read the library source).
3. **Run it.** Check out the branch, install from the lockfile, run build, lint, type-check and tests. Then run the changed behavior by hand once (CLI, request, UI). Report exact commands and results.
4. **Mutation sniff for tests.** Break the implementation on purpose (invert a condition, return a constant, delete a line) and rerun the new tests; any test that stays green for a changed behavior cannot fail. Quick tool: `mutmut` (Python), `stryker` (JS), or do 3 manual breaks.
5. **Test smell scan.** Look for: expected values computed by the same logic as the code, mocks that return what the assertion expects, assertions only on "no exception", snapshot of whatever it printed, `skip`/`xfail` added, broad `try/except` swallowing, tests that touch only the happy path, no negative or boundary case.
6. **Silent behavior changes.** Diff public signatures, defaults, error types, return shapes, log or metric names, migrations and config keys. Any change not mentioned in the PR text is a finding.
7. **Security and robustness smells.** Hardcoded secrets or example keys, string-built SQL or shell, disabled TLS or auth checks, `eval`/`exec`, overly broad CORS or permissions, swallowed errors, retry loops with no limit, logging of tokens or personal data.
8. **Decide.** Block on: nonexistent dependency, failing run, tests that cannot fail for the core behavior, unrequested behavior change, security smell. Otherwise approve with comments.

## Output

```markdown
## AI-generated code review: <PR/branch>
Request (verbatim or Assumption):
### Verdict: block | changes requested | approve
### Verified by running
| command | result |
|---|---|
### Findings
| id | severity (block/major/minor) | file:line | category (scope/dependency/test/behavior/security) | evidence | suggested fix |
|---|---|---|---|---|---|
### Scope map
| changed file | maps to part of request? |
|---|---|
### Test mutation results
| break applied | tests that failed | verdict |
|---|---|---|
```

## Quality checks

- [ ] Every new package and API was confirmed to exist, not assumed.
- [ ] The code was run and commands with results are listed.
- [ ] At least three deliberate breaks were tried against the new tests.
- [ ] Each finding has a file:line and evidence, not an opinion.
- [ ] Behavior changes absent from the PR text are called out.
- [ ] Nothing was approved on the strength of the PR description alone.

## References

- [Smell checklist and commands](references/checklist.md): open when running the mutation, dependency or secret checks.
