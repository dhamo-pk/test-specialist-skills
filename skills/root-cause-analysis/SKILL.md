---
name: root-cause-analysis
description: Investigate a defect or production incident by building a timeline, collecting evidence, testing hypotheses and separating trigger, root cause and contributing factors, and write a blameless report with fix, detection and prevention actions. Use when a bug escaped to production, an incident needs a post-mortem, or a failure keeps recurring.
---

# Root Cause Analysis

Reach a cause that is proven by evidence, then define actions that stop recurrence and shorten detection time.

## When to use

- A production incident or escaped defect needs a post-incident review.
- A failure recurs and earlier fixes did not hold.
- A team asks "why did our tests not catch this?"

Not for: writing the defect ticket (`bug-reporting`), explaining a flaky test (`flaky-test-triage`), or summarising release status (`test-reporting`).

## Inputs to gather

- Start and end of customer impact, with timezone; who was affected and the count of users or requests.
- Logs, traces, metrics, alerts, deploy history, config and feature flag changes for the window plus 24 hours before.
- Last known working version and first known broken version.
- Anything missing: write `Assumption:` or `Unknown` and list it as an evidence gap. Never fill a gap with a plausible story.

## Workflow

1. Write the timeline first, in UTC, one row per event, before any theory. Include deploys, config changes, traffic shifts, alerts, human actions, and the moment of first user impact.
2. Find the boundary: the change or event closest before the first impact. Use `git log --since` between the working and broken versions, deploy records and flag audit logs.
3. List 2 to 4 hypotheses. For each, name what evidence would confirm and what would refute it. Test the cheapest refutation first.
4. Reproduce or replay: run the failing input against the broken version and the working version. A cause is confirmed only when toggling it (revert, flag, config) removes the symptom, or a test fails before the fix and passes after.
5. Classify with these definitions:
   - Trigger: the event that made it visible (traffic spike, deploy, date change).
   - Root cause: the defect or missing control that, if absent, prevents recurrence of this class of failure.
   - Contributing factors: conditions that increased impact or delayed detection.
6. Use "5 whys" only as a prompt. Stop when the next answer is outside your team's control or you have 2 plausible branches; then split the chain. Never stop at "human error": ask which control allowed that error to reach production.
7. Analyse the escape: which test level should have caught it (unit, contract, integration, E2E, monitoring), and why it did not.
8. Define actions in three groups: fix (stop it now), detection (alert or test that would catch it in under 5 minutes), prevention (remove the class). Each action has an owner, a due date and a verification method.
9. Write the report blameless: describe systems and decisions, not people's faults.

## Output

```markdown
# RCA: <title>  (status: draft | reviewed)
- Impact: who, how many, duration, severity
- Detection: how and when found; time to detect / mitigate / resolve

## Timeline (UTC)
| Time | Event | Source |
|------|-------|--------|

## Evidence
| Claim | Evidence (log line, query, commit) | Confidence |
|-------|-------------------------------------|------------|

## Analysis
- Trigger:
- Root cause:
- Contributing factors:
- Why tests/monitoring missed it:
- Hypotheses rejected and why:

## Actions
| Type (fix/detect/prevent) | Action | Owner | Due | Verified by |
|---------------------------|--------|-------|-----|-------------|

## Open questions / evidence gaps
```

## Quality checks

- [ ] Timeline has timestamps with timezone and a source for every row.
- [ ] Root cause is confirmed by a toggle test or a failing-then-passing test, or marked `Unconfirmed`.
- [ ] Trigger, root cause and contributing factors are separate lines and not the same sentence.
- [ ] At least one detection action and one prevention action exist, not only a fix.
- [ ] Every action has a named owner role, a date and a way to verify it.
- [ ] No sentence assigns fault to a person.

## Pitfalls

- Stopping at the trigger ("the deploy did it"): ask why the deploy could break it unnoticed.
- Correlation as cause: two events close in time need a mechanism and a toggle test.
- Actions like "be more careful" or "add more tests": name the exact test or alert.

## References

- [references/investigation-queries.md](references/investigation-queries.md): open when you need concrete commands to build the timeline or bisect a regression.
