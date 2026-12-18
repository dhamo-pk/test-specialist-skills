---
name: release-readiness
description: Run a go/no-go review for a release by collecting evidence against exit criteria, recording risk acceptances with names, writing a decision record, and defining post-deploy smoke checks and rollback triggers. Use when a release candidate is ready for a decision, before a production deployment, or when asked whether it is safe to ship.
---

# Release Readiness

Workflow that ends in a recorded decision (Go, Conditional Go, No-Go), a verification plan for after deploy and explicit rollback triggers.

## When to use

- A release candidate needs a ship decision.
- A deployment window is booked and nobody has checked rollback or backups.
- A post-deploy verification plan is needed.

Not for: the test cycle summary itself (`test-reporting`), choosing what to test (`risk-based-testing`), or reviewing a single change (`pr-quality-review`).

## Inputs to gather

- Release scope: version, commit or build ID, change list, migrations, feature flags.
- Exit criteria from the project. If none exist, state `Assumption:` and propose the defaults in the Workflow.
- Test summary, open defects, risk register, non-functional results (performance, security, accessibility).
- Deployment plan, rollback plan, backup status, monitoring and on-call names.
- Missing evidence is a finding: mark it `Missing`, never assume it passed.

## Workflow

1. List the evidence items in the checklist from [references/readiness-checklist.md](references/readiness-checklist.md) and mark each Met, Not met, Missing or Not applicable with a link.
2. Apply exit criteria. Defaults when the project has none: zero open S1; zero open S2 without a workaround; all critical-path tests executed and passed; no unexplained flaky failures on critical paths; performance within 10% of the baseline or agreed budget; no open high-severity security finding.
3. Check data safety: a backup or snapshot taken before deploy, its name and completion status recorded, and a tested restore or forward-fix path for each migration. If any store lacks a backup, the result is No-Go until it is fixed.
4. Check rollback: the exact command or pipeline step, who runs it, time to complete, and whether it is safe after the migration ran. A release that cannot be rolled back needs a forward-fix plan and a stricter bar.
5. Record every accepted risk as one row: risk, impact, who accepted (a name and role), expiry date or release, mitigation. An acceptance without a name is not an acceptance.
6. Decide: Go (all Met), Conditional Go (conditions listed, each with owner and deadline before or just after deploy), No-Go (any unaccepted critical gap).
7. Define post-deploy verification: 5 to 10 smoke checks on critical paths, run within 15 minutes of deploy, with the dashboards and alerts to watch for the first 60 minutes.
8. Define rollback triggers as measurable thresholds, for example error rate above 2% for 5 minutes, p95 latency above 1.5x baseline for 10 minutes, any failed smoke check on a critical path, data integrity alert. Name who may call the rollback without further approval.
9. After deploy, record smoke results and close the decision record.

## Output

```markdown
# Release decision: <version> - <Go | Conditional Go | No-Go>
**Date / approvers (name, role):**

## Evidence vs exit criteria
| Criterion | Status | Evidence link | Note |
|---|---|---|---|

## Data safety and rollback
- Backup: name, ARN or ID, status, time
- Rollback: command/step, owner, duration, safe after migration? yes/no
## Accepted risks
| Risk | Impact | Accepted by | Expires | Mitigation |
|---|---|---|---|---|
## Conditions (if Conditional Go)
| Condition | Owner | Due |
|---|---|---|
## Post-deploy verification
| Check | Expected | Result |
|---|---|---|
## Rollback triggers
| Signal | Threshold | Window | Authority |
|---|---|---|---|
```

## Quality checks

- [ ] Every criterion has a status and a link or `Missing`, none left blank.
- [ ] Backup and rollback rows contain concrete identifiers or commands, not "yes".
- [ ] Each accepted risk names a person and an expiry.
- [ ] Rollback triggers are numeric with a time window.
- [ ] The decision follows from the table: a Missing critical item cannot yield Go.
- [ ] Smoke checks cover the top critical paths and are runnable by someone else.

## Pitfalls

- "Go" decided verbally: write the record before the window opens.
- Smoke tests that need test-only data not present in production.
- Rollback plan never exercised: schedule a dry run for risky releases.

## References

- [references/readiness-checklist.md](references/readiness-checklist.md): open when building the evidence table or smoke list.
