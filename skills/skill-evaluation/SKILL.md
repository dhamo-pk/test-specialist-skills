---
name: skill-evaluation
description: Measure whether an Agent Skill helps, using trigger evals, task evals with scripted and judged assertions, with-versus-without baselines and repeated runs for variance, and check each before-after change with counted deltas. Use when shipping or changing a skill, when asked if a skill works, or when comparing two versions of a skill.
---

# Skill Evaluation

Turn "this skill seems better" into counts: how often it activates when it should (and stays off when it should not), how often its output passes assertions, and what it costs versus no skill.

## When to use

- A skill is new and needs evidence that it triggers and helps.
- A skill text changed and you must prove the change did not regress anything.
- Two skills or two versions compete and one must be chosen.

Not for: reviewing the text itself (`skill-authoring-review`), checking safety of the skill (`skill-security-review`), or designing evals for an LLM product feature (`llm-evaluation-design`).

## Inputs to gather

- Skill folder, plus the names and descriptions of sibling skills.
- The harness: how to run an agent headless with and without the skill, and how to see which skills loaded.
- Existing eval set and its last results, if any.
- If no real user prompts exist, write `Assumption:` prompts and mark them synthetic. Never invent results; if a run was not executed, say so.

## Workflow

1. State the claim in one line: "With the skill, the agent does X on Y% more of Z tasks." No claim, no eval.
2. Build the trigger set: at least 10 should-trigger prompts (vary wording, length, implicit versus explicit) and 10 should-not-trigger prompts, of which at least half are near-misses that belong to a sibling skill. Format in [eval-formats](references/eval-formats.md).
3. Measure activation: for each prompt record whether the skill loaded. Report precision = correct activations / all activations, and recall = correct activations / should-trigger prompts. Defaults: recall at least 0.9, precision at least 0.9; both are judgment calls, state yours.
4. Build the task set: 8 to 15 realistic prompts with inputs attached, including 2 with missing information and 2 adversarial or off-scope. Each case lists assertions.
5. Write assertions in two tiers. Tier 1 is checked by script: required headings present, table columns match, no banned strings, JSON validates, files exist. Tier 2 is a rubric for what scripts cannot see (is the decision rule applied, is the assumption labelled). Judge tier 2 with a calibrated judge per `llm-judge-design`; spot check 20% by hand.
6. Run baselines on the same prompts: agent without the skill (control), and for a change, the old version. Fix model, temperature, tools and context for all arms.
7. Run each case N times. Default N=5 for judged cases, N=3 for scripted. Report pass rate per case as k/N, never a single run.
8. Compare arms with counts: cases improved, unchanged, regressed, each with k/N. A difference smaller than the run-to-run spread (cases that flip between runs) is noise; say so.
9. Gate a change: the same eval set runs before and after. Any case that passed N/N before and drops below N/N after blocks the change until explained. New cases may be added only after the before run.
10. Record cost: input plus output tokens, wall time, tool calls per run, median and p90, with and without the skill. Flag a skill that adds over 30% tokens for under 5 points of pass-rate gain (judgment call).
11. Version the eval set: store prompts, assertions, run config and results in the repo, tag the skill version, and never edit a case to make a result pass.

## Output

```markdown
# Skill eval: <skill> <version>
Claim: ...
Config: model, tools, N, date, harness command.

## Activation
| Set | Prompts | Fired | Precision | Recall |
|---|---|---|---|---|
Misfires: <prompt -> which skill fired>

## Task results
| Case | Tier 1 (k/N) | Tier 2 (k/N) | Baseline (k/N) | Previous version (k/N) | Delta |
|---|---|---|---|---|---|

## Change verification
Improved: n. Unchanged: n. Regressed: n (list, blocking).
Noise band: cases that flipped between runs: n.

## Cost
| Arm | Tokens median | Tokens p90 | Seconds median | Tool calls |
|---|---|---|---|---|

## Decision
ship / ship with fixes / hold, with the evidence line for each.
```

## Quality checks

- [ ] Every rate is shown as a count (k/N), not only a percentage.
- [ ] Near-miss negatives are at least half of the should-not-trigger set.
- [ ] Baseline and candidate used identical config.
- [ ] Tier 1 assertions run by script; the script is committed.
- [ ] Regressions on previously passing cases are listed and block the decision.
- [ ] No case was edited after seeing results.

## Pitfalls

- One run per case. Agents vary; a single pass proves nothing.
- Only testing prompts that name the skill. Real users do not.
- Judge and generator are the same model with no calibration. Calibrate per `llm-judge-design`.
- Adding cases that the new version passes, after the fact, to inflate the deltas.

## References

- [eval-formats](references/eval-formats.md): open when writing the trigger file, task cases, assertion scripts or the run loop.
