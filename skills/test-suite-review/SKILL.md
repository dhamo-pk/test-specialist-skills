---
name: test-suite-review
description: Review existing test code for tests that cannot fail, over-mocking, implementation coupling, unclear names, slow tests and coverage that proves nothing, using mutation testing to measure real strength. Use when auditing a test suite, reviewing a PR's tests, or when coverage is high but bugs still escape.
---

# Test Suite Review

Judge whether the tests would actually catch a defect, and report findings with severity and a concrete fix.

## When to use

- A suite has high coverage but regressions still ship.
- Reviewing tests written by a person or an AI assistant.
- Before trusting a suite as a merge gate.

Not for: flaky behaviour specifically (use `flaky-test-triage`), choosing what to run for a change (use `regression-test-selection`), or reviewing production code in a PR (use `pr-quality-review`).

## Inputs to gather

- Scope: directory, module or PR diff; language and test framework.
- Whether tests run locally and how long they take. Missing: read the tests statically and state `Assumption:` mutation results are not measured.
- Known escaped bugs, which show what the tests should have caught.

## Workflow

1. **Inventory.** Count tests per level, runtime per test (`pytest --durations=20`, `vitest --reporter=verbose`, `jest --json`), and coverage by module.
2. **Static scan for tests that cannot fail** (severity High):
   - no assertion, or only `assertTrue(True)` / `expect(x).toBeDefined()` where any value passes
   - assertion on a mock's own return value that the test configured
   - `try/except` or `catch` swallowing the failure, or `assert` inside a callback that never runs
   - skipped, commented out, or `xit` without an issue
   - async test missing `await` or returned promise
   - loop over an empty list, so zero assertions run
3. **Check over-mocking** (Medium to High): mocks of the unit's own collaborators in the same module, mocks of the database in a repository test, more mock setup lines than assertion lines. Rule: mock at process boundaries (network, clock, filesystem when slow); use real objects inside.
4. **Check implementation coupling** (Medium): asserting call counts or private methods, snapshot of an entire object where one field matters, assertions on log text, tests that break on a pure refactor. Fix: assert observable outcomes.
5. **Check names and structure** (Low): a name states behaviour and condition ("rejects expired token"), one reason to fail per test, arrange-act-assert visible, no logic (if, loops) in the test body, no shared mutable fixtures.
6. **Check speed** (Medium if a unit test exceeds 100 ms, default threshold): sleeps, real network, real clock, heavy setup repeated per test (move to a session fixture).
7. **Challenge coverage.** Line coverage says code ran, not that it was checked. Look for covered code with weak or no assertions.
8. **Measure with mutation testing** on the highest-risk module, not the whole repo:
   - JS/TS: `npx stryker run --mutate "src/billing/**/*.ts"`
   - Python: `mutmut run --paths-to-mutate src/billing` then `mutmut results`
   - Java: PIT via `mvn org.pitest:pitest-maven:mutationCoverage -DtargetClasses=com.acme.billing.*`
   Default bar: mutation score 70% for core logic (a judgment call; state the bar you use). For each surviving mutant, write what test would kill it. Ignore equivalent mutants (changes with no observable effect) and say so.
9. **Rank findings** and propose the smallest fix first.

## Output

```markdown
# Test suite review: <scope>
## Summary
Tests: N | Avg runtime | Line coverage | Mutation score (module, tool) | Verdict
## Findings
| ID | Severity | Location (file:line) | Category | Evidence | Fix |
|---|---|---|---|---|---|
(Categories: cannot fail, over-mocking, coupling, naming, slow, coverage gap)
## Surviving mutants
| Location | Mutation | Test that would kill it |
|---|---|---|
## Top 3 actions
```

Severity: High = test gives false confidence; Medium = test is brittle or slow enough to be ignored; Low = readability.

## Quality checks

- [ ] Each finding cites a file and line and shows the offending code or behaviour.
- [ ] Every High finding explains the defect that would slip through.
- [ ] Mutation testing ran on a named module, or its absence is stated.
- [ ] Equivalent mutants are separated from real survivors.
- [ ] Fixes are specific (replacement assertion or boundary), not "improve test".
- [ ] No test was judged only by its name.

## Pitfalls

- Treating the coverage percentage as the goal: adding assertion-free tests raises it and lowers trust.
- Running mutation tests on the whole repo first: hours of runtime. Scope to changed or critical modules, run incrementally (`stryker --incremental`).
- Demanding 100% mutation score; the last 10% is mostly equivalent mutants.

## References

- [references/smells-and-fixes.md](references/smells-and-fixes.md): open when you need before/after code for each smell or mutation tool configuration.
