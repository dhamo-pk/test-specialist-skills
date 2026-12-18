---
name: resilience-testing
description: Test how a system behaves when dependencies fail, using timeouts, retries, circuit breakers, failover, chaos experiments and DR drills with measured RTO and RPO. Use when asked to verify fault tolerance, plan a chaos experiment, review retry or timeout settings, or prove a recovery objective.
---

# Resilience Testing

Prove, with a hypothesis and measurements, that the system degrades gracefully and recovers within stated objectives.

## When to use

- A service gains a new dependency, or an existing one is unreliable.
- Retry, timeout or circuit breaker settings are being chosen or reviewed.
- A failover, backup restore or region evacuation must be proven (RTO, RPO).

Not for: load capacity (use `performance-testing`), attack scenarios (use `security-testing`), or flaky tests (use `flaky-test-triage`).

## Inputs to gather

- Architecture: dependencies per critical flow, sync or async, who owns each.
- Declared objectives: availability SLO, RTO (time to restore), RPO (data loss window). Missing: state `Assumption:` RTO 30 min, RPO 5 min and label them as defaults to be confirmed.
- Available environments. Missing non-prod environment: stop and report; do not experiment in prod.
- Observability: which dashboards or queries show steady state.

## Workflow

1. **Map failure points.** For each dependency list the failure modes: down, slow (latency 10x), error responses (5xx, 429), partial (a share of requests fail), corrupt response, DNS failure, expired credential.
2. **Rank** by impact on the critical flow times likelihood; test the top 5 first.
3. **Define steady state** as 2-3 measurable signals (e.g. checkout success rate above 99%, p95 under 800 ms).
4. **Write the hypothesis**: "When <dependency> returns 503 for 5 minutes, checkout success stays above 95% via <fallback>, and the circuit opens within 30 s."
5. **Set blast radius and abort conditions** before running: environment, percentage of traffic or instances affected, duration, and an abort rule (steady-state signal below threshold for 60 s means roll back at once). Name who can abort.
6. **Check configuration first** (cheap, finds most bugs): 
   - every outbound call has a timeout; connect timeout shorter than read timeout; total budget shorter than the caller's timeout
   - retries: capped (default 3 attempts), exponential backoff with full jitter, only for idempotent or keyed requests, never on 4xx except 429/408
   - circuit breaker: opens on error rate (default 50% over 20 calls) and probes half-open
   - bulkheads: separate pools per dependency so one slow dependency cannot exhaust shared threads
7. **Inject the fault** in non-prod with a tool that fits (see reference), under realistic background load.
8. **Observe** against the hypothesis: time to detect, time to degrade gracefully, time to recover, data lost or duplicated, alerts that fired (or did not).
9. **Remove the fault and verify recovery** returns to steady state without manual action; note retry storms after recovery.
10. **File findings** and re-run after fixes. Production experiments need explicit written approval from the service owner, a small blast radius and an on-call present.

## Output

```markdown
# Resilience experiment: <name>
## Hypothesis
## Steady state signals
## Blast radius and abort conditions
## Fault injected (tool, command, duration)
## Timeline
| Time | Event | Signal value |
|---|---|---|
## Result: hypothesis held | partly | failed
## Findings
| ID | Finding | Severity | Evidence | Fix |
|---|---|---|---|---|
## Measured: time to detect, time to recover (RTO), data loss (RPO)
## Follow-ups
```

For DR drills add a runbook table: step, owner, planned time, actual time, problem.

## Quality checks

- [ ] Hypothesis is falsifiable and names a number.
- [ ] Abort conditions and an owner exist before injection.
- [ ] Experiment ran in non-prod, or prod approval is quoted.
- [ ] RTO and RPO are measured values, not estimates.
- [ ] Retry settings were checked for jitter, cap and idempotency.
- [ ] Recovery was verified after the fault was removed.

## Pitfalls

- Retries at every layer multiply: 3 layers of 3 attempts is 27 calls on the dependency. Retry at one layer only.
- Testing "down" but not "slow": slow dependencies exhaust threads and are the common outage cause.
- A restore test that only checks the backup file exists. Restore into a clean environment and run a data check (see `data-migration-validation`).

## References

- [references/fault-injection.md](references/fault-injection.md): open when you need toxiproxy, Chaos Mesh, AWS FIS or retry code examples.
