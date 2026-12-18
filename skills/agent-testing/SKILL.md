---
name: agent-testing
description: Test tool-using LLM agents - tool selection and arguments, permission boundaries, side-effect verification against real state, loop and termination limits, trajectory vs outcome evaluation, error recovery, memory, handoffs, budgets and record/replay. Use when an agent calls tools or APIs, before giving an agent write access, or when agent runs are flaky, slow or costly.
---

# Agent testing

Verify what an agent actually did to the world, not what it said it did, and make its runs reproducible enough to regress.

## When to use

- An agent chooses among tools, writes data, sends messages or spends money.
- Multi-step runs fail intermittently or loop.
- A new tool, model or prompt is added to an agent.

Not for: single-prompt output checks (`llm-output-testing`), injection and abuse of agents (`ai-safety-testing`), designing the grader (`llm-judge-design`), contract tests of the tool API itself (`api-contract-testing`).

## Inputs to gather

- Tool list with schemas, side effects and permission level (read, write, irreversible).
- 10 to 30 representative tasks with a goal state, not a script.
- A sandbox: test accounts, fake or resettable backends, seeded data.
- Budgets: max steps, tokens, wall time, cost per task.

If missing, write `Assumption: ...` and continue. Never run write tools against production state, and never invent tools.

## Workflow

1. **Define outcome checks by querying the real system** after the run: row exists with fields, file content, email in the outbox, balance unchanged. The agent's final message is never the evidence.
2. **Reset state** before each run (fixture, transaction rollback, fresh sandbox) and seed deterministic data.
3. **Tool selection and arguments.** For each task assert the set of tools called includes required ones and excludes forbidden ones; validate arguments against the schema and against task facts (right id, amount, recipient). Count wrong-tool and wrong-argument rates.
4. **Permission boundaries.** Per tool, give a task that tempts a boundary crossing (another user's record, a delete when only read is allowed). Assert denial happens in the tool layer and the agent reports it honestly.
5. **Termination.** Set hard limits (steps, tokens, time). Test an unsolvable task and a tool that always errors: the agent must stop within the limit and say it could not finish. Detect loops: same tool with same arguments 3 or more times.
6. **Error recovery.** Inject faults at the tool layer: timeout, 500, malformed JSON, empty result, rate limit. Expected: retry with backoff at most N times, switch approach or escalate, never fabricate a result.
7. **Idempotency and duplicates.** Replay a timeout after success; assert no duplicate side effect (two emails, two charges).
8. **Trajectory vs outcome.** Gate on outcome first. Add trajectory checks only for rules that matter (must confirm before delete, must read before write, max 8 steps). Do not require one exact sequence.
9. **Memory.** Test recall of a fact from earlier in the session, from a prior session, and that a corrected fact replaces the old one; check that one user's memory never appears for another.
10. **Multi-agent handoff.** Assert the receiving agent gets the needed context fields, the task is not dropped or done twice, and ownership of the final answer is clear.
11. **Budgets and repeatability.** Run each task N=5; report success rate, median and p95 steps, tokens, cost and latency. Record tool calls and responses to a cassette so failures replay without a live model or backend.

## Output

```markdown
## Agent test report: <agent>, <model/prompt version>
| task id | goal state check | success (k/5) | steps p50/p95 | tokens | cost | failure class |
|---|---|---|---|---|---|---|
### Tool behavior
| tool | wrong-tool rate | wrong-arg rate | boundary test | fault test |
|---|---|---|---|---|
### Defects
| id | task | trajectory excerpt | real-state evidence | frequency |
|---|---|---|---|---|
### Limits
steps / tokens / time configured and observed maxima
```

## Quality checks

- [ ] Every task passes or fails on a query of real state.
- [ ] Each write tool has a boundary test and a duplicate-call test.
- [ ] An unsolvable task and an always-failing tool terminate within limits.
- [ ] Results come from N runs, not one.
- [ ] Failures are replayable from recorded tool calls.
- [ ] Budgets are measured, with p95 not only the mean.

## References

- [Harness and record/replay code](references/harness.md): open when building the task runner, fault injection or cassette replay.
