---
name: test-case-writing
description: Write and review manual or automated-ready test cases with ID, title, preconditions, steps, expected result, priority and requirement trace, one behavior per case, with a Gherkin variant. Use when drafting cases from conditions or requirements, when reviewing someone else's cases, or when a suite has duplicates and vague steps.
---

# Test Case Writing

Produce cases that another person can execute without asking questions and that fail for exactly one reason.

## When to use

- Converting test conditions or acceptance criteria into cases.
- Reviewing a case set for clarity, duplication and traceability.
- Rewriting vague cases into Gherkin scenarios.

Not for: deriving the conditions (`test-design-techniques`), deciding what the right expected value is (`test-oracle-design`), or reviewing an automated suite's health (`test-suite-review`).

## Inputs to gather

- Test conditions or acceptance criteria with requirement IDs.
- Test data rules, roles, environments and the product's exact UI or API wording.
- Missing wording or values: write `Assumption: ...` and continue. Never invent field names, endpoints or messages; use `<field>` placeholders only if the user accepts them.

## Workflow

1. One behavior per case. If the title needs "and", split it. If a failure could have two causes, split it.
2. Assign ID `<AREA>-<NNN>` (for example `CART-014`). IDs are never reused.
3. Write the title as `<actor/condition> -> <observable result>`, under 90 characters. Example: "Expired coupon -> rejected with message".
4. Preconditions: state, data and role needed, each verifiable. Prefer data created by the case over shared data.
5. Steps: numbered, one action each, imperative verb, concrete values. Maximum 10 steps; more means split or move setup to preconditions.
6. Expected result: observable and specific (value, message text, status code, record count). Place it on the final step or per step where results differ. See `test-oracle-design` if unsure.
7. Priority: P1 = money, data, security or core journey; P2 = main features; P3 = edge or cosmetic. Match the risk register if one exists.
8. Trace: requirement ID plus technique tag (EP, BVA, DT, ST, PW, EG).
9. Deduplicate: compare cases on (precondition state, input class, expected result). Same triple means keep one.
10. Run the review checklist in [review-checklist](references/review-checklist.md) on the full set.
11. Where the team uses BDD, use the Gherkin variant below.

## Output

```markdown
### CART-014: Expired coupon -> rejected with message
Priority: P2 | Trace: R7 (BVA) | Type: functional | Automation: candidate
Preconditions: cart holds 1 item; coupon SAVE10 expired yesterday (data created via fixture).
| # | Step | Expected |
|---|------|----------|
| 1 | Open cart | Cart shows 1 item, total 50.00 |
| 2 | Apply coupon SAVE10 | Message "Coupon expired" shown; total stays 50.00 |
```

Gherkin variant:

```gherkin
@R7 @P2
Scenario: Expired coupon is rejected
  Given a cart with 1 item priced 50.00
  And coupon "SAVE10" expired yesterday
  When the shopper applies coupon "SAVE10"
  Then the message "Coupon expired" is shown
  And the cart total remains 50.00
```

Rules for Gherkin: one When per scenario, Given sets state not actions, no UI selectors, use Scenario Outline plus Examples only when steps are identical and data differs.

## Quality checks

- [ ] Every case has ID, title, preconditions, steps, expected, priority and trace.
- [ ] No case has more than one behavior or more than 10 steps.
- [ ] Every expected result is observable and contains a value, message or state.
- [ ] No step says "verify it works" or "as expected": every step names its exact expected result.
- [ ] No two cases share the same precondition state, input class and expected result.
- [ ] Cases can run in any order; none depends on another case's side effects.

## Pitfalls

- Copying acceptance criteria as the title with no steps. Cases need concrete data.
- Hard-coded shared accounts that make cases collide. Create data per case.
- Expected results that restate the step ("user clicks Save -> user clicks Save").
- Giant Gherkin scenarios with 15 lines. Split them.

## References

- [review-checklist](references/review-checklist.md): open when reviewing a set of cases, with a scoring table and anti-pattern rewrites.
