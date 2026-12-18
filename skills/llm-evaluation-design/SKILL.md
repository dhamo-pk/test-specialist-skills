---
name: llm-evaluation-design
description: Plan an evaluation strategy for an LLM feature - tasks, failure modes, datasets, metrics, baselines, sample sizes and CI regression gates. Use when starting or fixing evals for a prompt, model or LLM-backed feature, when "it seems better" is the only evidence, or when choosing between models or prompt versions.
---

# LLM evaluation design

Produce an eval plan that can answer one question with evidence: does version B score at least as high as version A on the cases that matter, and by how much?

## When to use

- A new LLM feature needs a way to decide "good enough to ship".
- A prompt, model or retrieval change needs a regression gate.
- Existing evals have a high pass rate but users still complain.

Not for: designing the grader prompt itself (`llm-judge-design`), checking one output's format or groundedness in the app (`llm-output-testing`), retrieval metrics (`rag-evaluation`).

## Inputs to gather

- The task in one sentence and who consumes the output (user, downstream code, another model).
- What a bad output costs: wrong answer, unsafe answer, malformed output, slow answer.
- Any production logs, support tickets or existing test prompts.
- Model, prompt and temperature settings under test.

If something is missing, write `Assumption: ...` and continue. Never invent traffic numbers or user types.

## Workflow

1. **List failure modes first.** Write 8 to 15 concrete ones from logs, tickets or a 30-minute error-analysis pass on 50 real outputs (label each with a free-text note, then cluster). Examples: wrong fact, ignores constraint, invalid JSON, over-refusal, leaks system prompt.
2. **Pick a check type per failure mode**, cheapest first: exact or structural (schema, regex, code execution, unit tests on generated code) then model-graded then human review. Use a model grader only where code cannot decide.
3. **Build the dataset in four slices**: golden (hand-written, expected behavior known), production sample (real inputs, scrubbed of personal data), adversarial (known failure modes, injection, long or empty input), synthetic (generated, then human-reviewed before use). Default start: 100 cases, at least 10 per failure mode.
4. **Fix the unit of comparison**: same cases, same settings, N runs per case when temperature is above 0 (default N=3; report the pass rate per case, not only overall).
5. **Set a baseline.** Run the current production prompt and a trivial baseline (a fixed template or rules). Record scores in a versioned file with prompt hash, model id, dataset version, date.
6. **Size it.** For a pass rate p on n cases the 95% interval is about +/- 1.96*sqrt(p(1-p)/n). At p=0.9, n=100 gives +/- 6 points: too wide to detect a 3 point change. Use paired comparison on the same cases and report discordant pairs (A pass B fail, A fail B pass).
7. **Define the gate.** Example default: no slice drops more than 3 points, no critical failure mode regresses at all, overall not below baseline minus the interval. Hard-fail cases (safety, schema) gate at 100%.
8. **Wire to CI** with a small fast subset (about 30 cases, under 2 minutes) on every change, and the full set nightly or on prompt/model change.
9. **Guard against leakage**: keep a held-out test split never used for prompt tuning; do not paste test cases into prompts or in-prompt examples; refresh 10% of cases each quarter.

## Output

```markdown
## Eval plan: <feature>
Task / consumer / cost of failure: ...
### Failure modes
| id | failure mode | example | check type | severity |
|---|---|---|---|---|
### Datasets
| slice | n | source | reviewed by | version |
|---|---|---|---|---|
### Metrics and gates
| metric | how computed | baseline | gate |
|---|---|---|---|
### Run protocol
settings, N runs, seeds, CI subset vs full run
### Open assumptions
```

## Quality checks

- [ ] Every failure mode has a check type and at least 10 cases.
- [ ] Each gate is a number with the interval or pair-count rationale.
- [ ] A baseline score exists and is versioned.
- [ ] No test case appears in a prompt, few-shot example or tuning set.
- [ ] Model-graded checks name a calibration step (see `llm-judge-design`).
- [ ] Synthetic cases were human-reviewed.

## Pitfalls

- Averaging one big score hides a slice that collapsed. Report per slice.
- Tuning the prompt on the same cases used for the gate inflates results. Use a held-out split.
- Comparing runs with different temperatures or dataset versions is meaningless. Pin both.

## References

- [Metrics and sample size](references/metrics-and-sizing.md): open when choosing metrics or computing intervals and paired tests.
