---
name: test-reporting
description: Produce a test summary report for a cycle or release, or a short daily status, comparing planned vs executed testing with defects by severity, risk coverage, open risks and a clear recommendation. Use when stakeholders ask where testing stands, at the end of a test cycle, or when metrics are being reported without decisions behind them.
---

# Test Reporting

Give decision makers an honest picture of what was tested, what was not, what is broken and what you recommend.

## When to use

- End of a test cycle or release candidate.
- Daily or weekly status during a cycle.
- Replacing a metrics dump with a report that supports a decision.

Not for: the go/no-go decision itself (`release-readiness`), writing individual defects (`bug-reporting`), or choosing what to test (`risk-based-testing`).

## Inputs to gather

- The test plan or scope list, with the planned count per area.
- Executed results per area: passed, failed, blocked, not run.
- Defect list: id, severity, status, area, found-in build.
- Risk or requirement list with the tests mapped to each.
- Build under test and environment. If a number is not available, write `Not measured`. Never estimate a figure and present it as measured.

## Workflow

1. Fix the scope line: build, environment, dates, what was out of scope and why.
2. Build the plan-vs-actual table per area: planned, executed, passed, failed, blocked, not run. Compute execution rate as executed divided by planned, and pass rate as passed divided by executed. Show both numerators and denominators.
3. Report blocked and not-run tests as risk, not as neutral. If not run exceeds 10% of planned in any high-risk area, mark the area Red.
4. Tabulate defects by severity and status (open, fixed-unverified, verified, deferred). List every open S1 and S2 individually with id and impact.
5. Map coverage to risks or requirements: for each top risk, state covered, partially covered or uncovered, with the evidence.
6. Compare with the previous cycle where one exists: new open defects, closed, trend of escaped defects. Use trends only if both cycles share a scope.
7. Apply the traffic light: Green (exit criteria met), Amber (met with named accepted risks), Red (any open S1, any open S2 without workaround, or exit criteria missed). Use your project's exit criteria if they exist; otherwise state `Assumption:` and the defaults above.
8. Write the recommendation in one sentence with a condition list: ship, ship with conditions, or do not ship, and what would change it.
9. For a daily variant, cut to: yesterday done, today planned, new blockers, new S1/S2, status colour.

## Output

```markdown
# Test summary: <release/cycle> (status: Green | Amber | Red)
**Build / env / dates:**  **Out of scope:**

## Recommendation
<one sentence> Conditions: 1. ... 2. ...

## Plan vs actual
| Area | Planned | Executed | Passed | Failed | Blocked | Not run | Risk |
|------|---------|----------|--------|--------|---------|---------|------|

## Defects
| Severity | Open | Fixed, unverified | Verified | Deferred |
|---|---|---|---|---|
Open S1/S2: id - title - impact - workaround - owner

## Risk coverage
| Risk / requirement | Tests | Result | Gap |
|---|---|---|---|

## Open risks and accepted risks (name who accepted)
## Evidence links
```

## Quality checks

- [ ] Every percentage shows its numerator and denominator.
- [ ] Blocked and not-run counts are visible, not folded into "pass rate".
- [ ] Each open S1 and S2 is listed by id, not only counted.
- [ ] The recommendation is one clear sentence with conditions.
- [ ] No vanity metrics (total test count, lines of test code) without a decision they support.
- [ ] Anything not measured is labelled `Not measured`.

## Pitfalls

- A 98% pass rate that hides the 2% in payments: always show by area and risk.
- Reporting defect counts without age or status.
- Mixing scopes across cycles then showing a trend.

## References

- [references/report-variants.md](references/report-variants.md): open when writing the daily status or deciding which metrics to drop.
