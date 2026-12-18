---
name: requirements-to-tests
description: Workflow that turns a requirement into reviewed test cases and a traceability matrix by chaining requirements-review, risk-based-testing, test-design-techniques and test-case-writing, with defined handoffs and stop points. Use when given a story, epic or spec and asked for a full test design, or when coverage must be traceable to requirements.
---

# Requirements to Tests

Run four skills in order, pass a defined artifact between each, and finish with a matrix that proves every requirement has cases.

## When to use

- A new story or epic needs complete test design, not just the happy path.
- An audit or reviewer needs requirement-to-case traceability.
- You want a repeatable path from text to cases.

Not for: only reviewing the text (`requirements-review`), only the overall plan (`test-strategy`), or the release decision (`release-readiness`).

## Inputs to gather

- Requirement text and linked specs, with IDs if they exist (else assign `R1...`).
- Risk context: users affected, money or data involved, change size.
- Output preferences: manual table or Gherkin, automation target.
- Gaps: record `Assumption:` and continue; never invent requirements, limits or fields.

## Workflow

1. Stage 1, review. Run `requirements-review`. Handoff A: statement list with IDs and verdicts, ranked questions, assumptions.
   - Stop point 1: if the verdict is "Not ready" (more than 30% of criteria untestable), return the questions and stop. Do not design cases for untestable text.
2. Stage 2, risk. Run `risk-based-testing` on the statements marked Testable or Needs data. Handoff B: risk register with depth per item (High, Medium, Low).
   - Skip rule: for a single small story with fewer than 5 statements, assign depth directly (money, data or security = High) and note "register skipped".
3. Stage 3, design. Run `test-design-techniques` per statement, using depth: High gets full technique coverage plus error guessing, Medium gets partitions and main negatives, Low gets one happy-path condition. Handoff C: conditions table (ID, requirement, technique, condition, expected source).
4. Stage 4, write. Run `test-case-writing` on the conditions. Use `test-oracle-design` for any condition whose expected source is blank. Handoff D: cases with trace IDs.
   - Stop point 2: if more than 10% of conditions still lack an expected source, list them as open questions and mark those cases `Blocked`.
5. Stage 5, trace. Build the matrix: one row per statement, columns for risk level, conditions, case IDs and status. Check coverage rules below.
6. Stage 6, summary. Report counts per stage, open questions, blocked cases and assumptions, in under 150 words.

### Coverage rules for the matrix

- Every Testable statement has at least one case.
- Every High statement has at least 3 cases, including one negative.
- Every case traces to a statement or is labelled `EG`.
- A statement with no case must show a reason (out of scope, blocked, waived).

## Output

```markdown
# Requirements to tests: <story>
## Stage status
| Stage | Skill | Artifact | Result |
|---|---|---|---|

## Traceability matrix
| Req ID | Statement | Verdict | Risk | Conditions | Case IDs | Status (Covered/Blocked/Waived) |
|---|---|---|---|---|---|---|

## Open questions
| # | Impact | Question | Blocks |
|---|---|---|---|

## Cases
(see test-case-writing output template)

## Assumptions
```

## Quality checks

- [ ] Both stop points were evaluated and the decision is written down.
- [ ] Each handoff artifact (A to D) exists and was consumed by the next stage.
- [ ] Matrix has no statement without cases or a stated reason.
- [ ] High-risk statements have a negative case and boundary or rule coverage.
- [ ] Orphan cases (no requirement) are only `EG`.
- [ ] All assumptions are labelled and listed once.

## Pitfalls

- Skipping stage 1 because the text "looks fine". Most untestable criteria surface there.
- Designing High-risk and Low-risk items to the same depth, which wastes effort.
- Continuing after a stop point. Return questions instead of guessing.
- Matrix rows added at the end rather than as cases are written; keep it updated per stage.
