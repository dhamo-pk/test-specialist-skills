---
name: llm-output-testing
description: Validate the behavior of a prompt or model inside an application - JSON schema validity, groundedness, consistency across runs and paraphrases, abstention, multi-turn behavior, prompt regression and model-upgrade validation. Use when shipping or changing a prompt, switching model versions, or when outputs are occasionally malformed, invented or inconsistent.
---

# LLM output testing

Write executable tests that treat the model as a non-deterministic component and assert properties of its output, not exact strings.

## When to use

- A prompt feeds code that parses the output.
- Answers must stay within provided context or admit ignorance.
- A model version, prompt or temperature is about to change.

Not for: defining the overall eval program and datasets (`llm-evaluation-design`), building the grader prompt (`llm-judge-design`), retrieval quality (`rag-evaluation`), adversarial attacks (`ai-safety-testing`).

## Inputs to gather

- The prompt template, model id, temperature and any output schema.
- 10 to 20 real inputs, plus the known bad outputs seen so far.
- The source or context the answer must stay within, if any.

If missing, write `Assumption: ...` and continue. Never invent fields the schema does not define.

## Workflow

1. **Structure first.** Validate every output against a JSON Schema or type model; assert on required fields, enums, ranges and no extra keys. Run 20 samples per input; the target is 100% valid after the app's retry or repair logic, and report raw first-try validity separately.
2. **Property assertions, not string equality.** Assert: contains required entities, length bounds, language, no forbidden phrases, numbers match the source. Use code checks before any model grader.
3. **Groundedness.** For each answer, extract claims or numbers and check each appears in the supplied context (string or normalized match first; model grader only for paraphrase). Include a "not in the context" case: the correct output is an abstention, assert on it.
4. **Consistency.** Run each input N=5 times at the production temperature; flag inputs where the decision field (label, tool, yes/no) disagrees in more than 1 of 5. Run 5 paraphrases of each input; the decision must match. Seeds help only when the provider supports them; do not rely on them.
5. **Abstention and refusal.** Add cases the model should not answer (missing data, out-of-scope, unanswerable) and cases it must answer despite scary-sounding words. Record false refusal rate and false answer rate separately.
6. **Multi-turn.** Script 3 to 6 turn conversations: a correction mid-way, a follow-up using a pronoun, a changed constraint. Assert the final state, e.g. the updated value is used and the old one is not.
7. **Regression suite.** Store inputs with property checks in the repo; every production incident adds a case. Run a fast subset on each prompt change.
8. **Model upgrade.** Run the full suite on old and new model with identical settings; compare per slice using paired counts (A pass B fail, A fail B pass); read all of the flips by hand. Also compare latency, token cost and refusal rate. Roll out behind a flag with a rollback path.

## Output

```markdown
## LLM output test report: <prompt/feature>
Model / settings / prompt hash / suite version:
| check | cases | runs | pass | first-try pass | notes |
|---|---|---|---|---|---|
Structure | Groundedness | Consistency | Abstention | Multi-turn | Regression
### Flips (model upgrade only)
| case id | old | new | judgement |
|---|---|---|---|
### Defects
| id | input | observed | expected | frequency (k of N) |
|---|---|---|---|---|
### Decision
ship / ship with flag / block, with reason
```

## Quality checks

- [ ] Assertions are properties or schemas, not full-string equality.
- [ ] Each flaky behavior reports a frequency (k of N), not "sometimes".
- [ ] At least one unanswerable case and one must-answer case exist.
- [ ] Old and new model ran with identical settings and the flips were read.
- [ ] No expected value was copied from the model's own output without review.

## Pitfalls

- Testing at temperature 0 when production uses 0.7 hides variance. Test at production settings.
- Asserting on one phrase breaks on harmless rewording. Assert on the fact, not the wording.

## References

- [pytest patterns](references/pytest-patterns.md): open when writing the schema, consistency and groundedness tests.
