---
name: bug-reporting
description: Write or rewrite reproducible bug reports with a clear title, minimal steps, expected vs actual, evidence, frequency, severity and priority. Use when logging a defect, reviewing a vague bug ticket, or triaging reports that cannot be reproduced.
---

# Bug Reporting

Produce a report that a developer who has never seen the problem can reproduce in under 5 minutes and triage without a follow-up question.

## When to use

- You found a defect and need to log it.
- An existing ticket says "doesn't work" and must be rewritten.
- Triage needs consistent severity and priority.

Not for: finding the underlying cause of a production incident (`root-cause-analysis`), structuring a test session (`exploratory-testing`), or summarising many defects for a release (`test-reporting`).

## Inputs to gather

- Exact build, version or commit; environment; browser/OS/device; account role; feature flags.
- The action sequence as actually performed, and any data used.
- Evidence: error text, console log, network trace or HAR, screenshot or video, request or trace ID.
- If any item is unknown, write `Not captured` and do not guess. Never invent environments, endpoints or IDs.

## Workflow

1. Reproduce at least twice. Record the count: `3 of 3`, `2 of 5`. If it never reproduces again, file as `Not reproduced` with the evidence from the first occurrence.
2. Reduce the steps. Remove every step whose removal still shows the bug. Target 8 steps or fewer, each one action.
3. Write the title: `<Where>: <what happens> when <condition>`. Example: `Checkout: total shows 0.00 when coupon SAVE10 is applied twice`. No words like "broken" or "issue" without a symptom.
4. State expected vs actual as observable facts, with the source of the expectation (spec section, previous behaviour, standard).
5. Attach evidence with names that say what they show. Redact tokens and personal data first.
6. Assign severity (technical impact) and priority (business urgency) separately using [references/severity-guide.md](references/severity-guide.md). Defaults: severity from the table; priority is proposed, and the owner decides.
7. Add workaround if one exists, and frequency (always, intermittent with ratio, once).
8. Mark facts versus hypotheses. A suspected cause goes under `Suspected cause (unverified)` only.
9. Search for duplicates by error message and area; link rather than re-file.

## Output

```markdown
**Title:** <Where>: <what happens> when <condition>

**Environment:** build/version | env | browser/OS/device | role | flags
**Severity:** S1-S4 (reason) | **Priority:** P1-P4 (proposed) | **Frequency:** 3 of 3

**Preconditions:** data/state needed

**Steps to reproduce**
1. 
2. 

**Expected:** ... (source: ...)
**Actual:** ...

**Evidence:** file names, log lines, request ID
**Workaround:** none | ...
**Suspected cause (unverified):** optional
**Related:** duplicate/regression links
```

## Quality checks

- [ ] Title names the location and the symptom, under 100 characters.
- [ ] Every step is one action and the steps were run from a clean state.
- [ ] Expected and actual differ in one observable way and are not opinions.
- [ ] Build and environment are exact or marked `Not captured`.
- [ ] Severity and priority are both present and not equal by habit.
- [ ] No blame wording (such as "developer forgot") and no unverified cause stated as fact.
- [ ] Secrets and personal data are removed from attachments.

## Pitfalls

- Multiple defects in one ticket: split them; each needs its own severity.
- "Sometimes fails": give the ratio and what you varied. If nothing was varied, say so.
- Screenshot only: add the text of the error so it is searchable.

## References

- [references/severity-guide.md](references/severity-guide.md): open when assigning severity or priority, or rewriting a weak report.
