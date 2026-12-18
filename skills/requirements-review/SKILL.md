---
name: requirements-review
description: Review a requirement, user story or spec for ambiguity, gaps, conflicts and untestable acceptance criteria before any test is written. Use when a story is about to enter a sprint, when a spec is handed over for test planning, or when asked "is this testable?".
---

# Requirements Review

Turn a requirement into a ranked question list and a testability verdict per acceptance criterion, so defects are found before code or tests exist.

## When to use

- A story, epic or spec needs a test-readiness check.
- Acceptance criteria look thin, vague or contradictory.
- Someone asks for Given/When/Then wording.

Not for: choosing test techniques (`test-design-techniques`), scoring risk (`risk-based-testing`), or writing the cases (`test-case-writing`).

## Inputs to gather

- The requirement text, plus linked designs, API specs and prior tickets.
- Actors, platforms and any stated non-functional targets.
- If something is missing, write `Assumption: ...` and continue. Never invent endpoints, fields, limits or roles.

## Workflow

1. Split the text into atomic statements. One statement = one verifiable claim. Number them `R1, R2, ...`.
2. Scan each statement against the defect classes in [defect-checklist](references/defect-checklist.md). Tag every finding with a class code (AMB, GAP, CON, UNT, IMP, DEP).
3. Flag weasel words: "fast", "user-friendly", "appropriate", "etc.", "as needed", "should", "supports", "quickly", "large". Each needs a number, a list or a reference.
4. Check the four mandatory gaps for every behavior: invalid input, empty/zero state, permission denied, failure of a dependency. Missing = GAP finding.
5. Cross-check statements against each other and against linked docs for conflicts (two different limits, two different owners of a rule).
6. Give each acceptance criterion a verdict:
   - `Testable`: has an observable result and a concrete value or state.
   - `Needs data`: testable once a number, list or format is supplied.
   - `Untestable`: subjective or unobservable. Propose a measurable replacement.
7. Rank questions by impact: High = blocks writing any case or could cause a wrong build, Medium = changes expected results, Low = wording only. Ask High first; cap the list at 15 and group duplicates.
8. For every criterion that is not `Testable`, draft a Given/When/Then rewrite using only facts in the source or marked assumptions.
9. Stop point: if more than 30% of criteria are `Untestable`, report "not ready for test design" and do not proceed to cases.

## Output

```markdown
# Requirements review: <story id/title>
Verdict: Ready | Ready with assumptions | Not ready  (X of Y criteria testable)

## Statements
| ID | Statement | Verdict | Finding class | Note |
|---|---|---|---|---|

## Questions (ranked)
| # | Impact | Question | Statement IDs | Default assumption if unanswered |
|---|---|---|---|---|

## Rewrites
- R3 (was: "page loads fast")
  Given a logged-in user on 4G, When the dashboard opens, Then it is interactive in <= 2.5 s at p95.
  Assumption: 2.5 s is a placeholder target pending product confirmation.

## Assumptions
```

## Quality checks

- [ ] Every statement has an ID and a verdict.
- [ ] Every High question names the statement it blocks and a default assumption.
- [ ] No rewrite contains a number or rule that is not in the source or labelled `Assumption:`.
- [ ] Each criterion with "Untestable" has a measurable replacement.
- [ ] The four mandatory gaps (invalid, empty, denied, dependency failure) were checked per behavior.
- [ ] Questions are deduplicated and number 15 or fewer.

## Pitfalls

- Rewriting the requirement silently. Always show the original beside the rewrite.
- Asking questions the document already answers. Search linked material first.
- Treating "should" as optional. Ask whether it is mandatory and record the answer.

## References

- [defect-checklist](references/defect-checklist.md): open when scanning statements; has class codes, trigger phrases and example questions.
