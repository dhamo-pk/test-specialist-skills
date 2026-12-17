---
name: flaky-test-triage
description: Confirm that a test is flaky, classify the cause (timing, order, shared state, environment, external dependency, data, real race), apply the fix pattern, and manage quarantine with owner and expiry. Use when a test passes and fails on the same code, when CI needs reruns to go green, or when asked to reduce flake rate.
---

# Flaky Test Triage

Turn "it sometimes fails" into a reproduced failure, a named cause class, a fix, and a metric that shows the suite got healthier.

## When to use

- A test fails on one run and passes on rerun with no code change.
- CI is rerun routinely to get a green build.
- A quarantine list exists but nobody owns it.

Not for: a test that fails every time (use `root-cause-analysis`), reviewing test quality in general (use `test-suite-review`), or making CI faster (use `ci-test-optimization`).

## Inputs to gather

- Test id, framework, failing logs and CI links for at least 3 failures. Missing: ask for the CI run history; if unavailable, state `Assumption:` the failure rate is unknown and measure it in step 1.
- How the suite runs: parallel workers, random order, shared services, retry plugin settings.
- Recent changes: dependency bumps, runner image, infrastructure.

## Workflow

1. **Measure.** Rerun the single test in a loop and record pass count, seed and order:
   - pytest: `pytest path::test -p no:randomly --count=50` (pytest-repeat) then again with `-p randomly`
   - Jest/Vitest: `for i in $(seq 50); do npx vitest run file -t "name" || echo fail $i; done`
   - Playwright: `npx playwright test file -g "name" --repeat-each=30 --workers=4`
   Flaky means at least one fail in 50 with no code change. Zero fails alone: rerun with the whole file, then the whole suite, same workers as CI.
2. **Bisect the conditions.** Alone vs in file vs in suite; 1 worker vs N; random seed fixed vs varied; local vs CI container (restrict CPU to 1 core to expose timing). The smallest setup that still fails is the reproduction.
3. **Classify** using this table; pick the first row whose signal matches:

| Class | Signal | Fix pattern |
|---|---|---|
| Timing or async | Fails more under CPU limit; sleeps or fixed timeouts | Wait on a condition (auto-waiting locator, poll with deadline, await the event); never add a longer sleep |
| Order dependence | Passes alone, fails after another test; seed-sensitive | Make setup and teardown per test; remove module-level state; run with random order in CI |
| Shared state | Fails only in parallel; same row, file, port or queue | Unique ids per test, per-worker schema or temp dir, ephemeral port 0 |
| Environment | Fails on one runner or image; clock, locale, timezone, resources | Pin versions, set TZ and locale in the test, raise explicit resource limits |
| External dependency | Network error, rate limit, third-party outage | Stub or record at the boundary, contract-test the real one separately |
| Test data | Collision, expired token, date-dependent value | Generate per test (see `test-data-design`), inject clock |
| Real product race | Fails in the test and users report the same symptom | Report as a bug with the repro; fix the product, keep the test |

4. **Prove the cause** before fixing: make the failure deterministic (inject a delay, force the order, throttle CPU). If you cannot, the diagnosis is a guess; say so.
5. **Fix at the root.** Banned fixes: blind retries, longer sleeps, deleting the assertion. A retry is allowed only as a stopgap with a ticket.
6. **Verify** with 100 consecutive passes in the failing conditions (default; use 200 if the original rate was below 2%).
7. **Quarantine only when the fix is not immediate:** tag the test (`@flaky` or a skip marker with reason), file an issue with owner and expiry date (default 14 days), keep it running in a non-blocking job so data keeps coming. At expiry: fix or delete, not extend silently.
8. **Track the flake rate:** failures that pass on rerun divided by total runs, per test and suite, weekly. Target under 1% suite-level (default). Report the top 10 flaky tests by failures.

## Output

```markdown
# Flaky test report: <test id>
## Evidence
| Condition | Runs | Failures | Seed or order |
|---|---|---|---|
## Reproduction (smallest setup)
## Classification: <class> - signal observed
## Root cause (file:line)
## Fix and verification (runs, consecutive passes)
## Quarantine (if any): owner, issue, expiry
## Suite flake rate: before -> after
```

## Quality checks

- [ ] Flakiness was measured with a run count, not assumed.
- [ ] The cause class has an observed signal, not a hunch.
- [ ] The fix is not a retry, longer sleep or removed assertion.
- [ ] Verification ran under the conditions that failed.
- [ ] Any quarantined test has owner and expiry.
- [ ] A possible product race was considered before blaming the test.

## Pitfalls

- Retry plugins hide the rate; keep recording first-attempt failures.
- "Fixing" by serialising the whole suite hides shared state and slows CI.
- Time-dependent tests failing near midnight, month end or DST: inject a clock.

## References

- [references/fix-patterns.md](references/fix-patterns.md): open when you need code for waits, polluter bisecting, parallel isolation, time freezing, or the flake-rate query.
