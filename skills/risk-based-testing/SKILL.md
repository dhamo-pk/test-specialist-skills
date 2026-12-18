---
name: risk-based-testing
description: Prioritise testing by likelihood and impact of failure and create a scored risk register with a mapping from risk level to test depth. Use when scope exceeds the time available, when planning a release, or when asked what to test first.
---

# Risk-Based Testing

Score product risks, map each score to a test depth, and state the residual risk that remains after the plan.

## When to use

- More to test than time allows and someone must choose.
- Release planning or a go/no-go needs a defensible test focus.
- A change touches more than one area and regression scope is unclear.

Not for: the overall plan document (`test-strategy`), choosing techniques for one feature (`test-design-techniques`), or selecting regression tests from a diff (`regression-test-selection`).

## Inputs to gather

- Feature or component list, with change size and who owns each.
- Defect history, incident reports, production usage data if available.
- Business impact notes: revenue, legal, safety, reputation.
- If usage or defect data is missing, write `Assumption: ...` for each guessed score and flag it for confirmation. Never invent incident history.

## Workflow

1. List risk items as "what could go wrong" statements tied to a feature, for example "Refund is paid twice on retry". Aim for 10 to 30 items; merge near-duplicates.
2. Pick a scale and state it in the output. Default: 1-3 for small scopes, 1-5 for larger ones. Definitions are in [scales-and-depth](references/scales-and-depth.md).
3. Score Likelihood (L) from evidence: code churn, complexity, new technology, past defects, team familiarity, number of integrations. Write the evidence in the row; a score with no evidence is an assumption.
4. Score Impact (I) from the worst credible outcome: money, data loss or exposure, safety, legal, users affected, recoverability.
5. Compute Score = L x I. Do not average. A 5x1 and a 1x5 differ, so keep both numbers visible.
6. Apply override rules: any item with I at maximum (security, data loss, money, safety, legal) gets at least Medium depth regardless of L.
7. Map score bands to depth using the table in the references. Default bands on 1-5: 15-25 High, 6-14 Medium, 1-5 Low.
8. Assign techniques and level per item (for example boundary values at API level, exploratory charter for UI) and an owner.
9. Allocate time: default split 60% High, 30% Medium, 10% Low of available test effort. State if you change it.
10. Write the residual risk statement: what is deliberately untested or lightly tested, the risk accepted, and who accepts it.
11. Re-score after each cycle or when a defect escapes; log score changes with a reason.

## Output

```markdown
# Risk register: <release/feature>
Scale: 1-5 L and I. Bands: High 15-25, Medium 6-14, Low 1-5.

| ID | Risk (what could go wrong) | Area | L | I | Score | Level | Evidence | Test depth | Technique / level | Owner |
|---|---|---|---|---|---|---|---|---|---|---|

## Test depth plan
| Level | Items | Effort share | Entry |
|---|---|---|---|

## Residual risk
- Not tested: ...
- Lightly tested: ...
- Accepted by: <name/role>, on <date>
```

## Quality checks

- [ ] Scale definitions are printed in the output.
- [ ] Every L score has evidence or is labelled `Assumption:`.
- [ ] Score is L x I, with L and I both visible.
- [ ] Max-impact items were not left at Low depth.
- [ ] Every High item has a named technique and owner.
- [ ] Residual risk names an accepting person or role.

## Pitfalls

- Scoring areas, not failures. "Checkout" is not a risk; "double charge on retry" is.
- Everything ends up High. Force a distribution: if over 40% are High, raise the bar for impact or split items.
- Scoring once and never updating. Re-score on each escape.
- Scores that are consensus guesses. Use change data first: `git log --since=3.months --name-only | sort | uniq -c | sort -rn | head -20` finds churn hotspots.

## References

- [scales-and-depth](references/scales-and-depth.md): open when defining L and I scales or mapping score bands to test depth.
