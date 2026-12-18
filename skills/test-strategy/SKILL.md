---
name: test-strategy
description: Produce a one-page test strategy for a feature, release or project covering scope, test levels, environments, data, tooling, entry and exit criteria, risks and schedule. Use when starting a project or release, when asked "how will we test this?", or when a team has tests but no agreed plan.
---

# Test Strategy

Write a short, decision-oriented strategy that a team can approve in one meeting and a new tester can execute from.

## When to use

- Kick-off of a feature, release or new product.
- Stakeholders ask what will and will not be tested.
- Entry and exit criteria are undefined or disputed.

Not for: scoring individual risks (`risk-based-testing`), deriving cases (`test-design-techniques`), or the end-to-end requirement flow (`requirements-to-tests`).

## Inputs to gather

- Scope: feature list or epic, target release date, team size and skills.
- Architecture: components, integrations, data stores, platforms.
- Existing assets: current suites, CI, environments, past defect data.
- Constraints: compliance, budget, freeze dates.
- Missing input: state `Assumption: ...` and continue. Never invent environments, tools or dates.

## Workflow

1. Define scope. List In scope and Out of scope as bullet lists; each Out item gets a reason and an owner who accepts the gap.
2. Choose levels using the table in [levels-and-criteria](references/levels-and-criteria.md). Default split for a service: most tests at unit level, fewer at integration/contract, and E2E only for critical journeys. Justify any deviation in one line.
3. For each level state: who writes it, where it runs (local, PR, nightly), and a target such as "unit under 5 min on PR".
4. Name environments (local, CI, staging, prod-like) and for each: data source, who can deploy, what is mocked. Mark "unavailable" environments as risks, not as gaps to ignore.
5. Define test data approach: synthetic by default, masked copies only if compliance allows; name refresh cadence and the reset method.
6. Select tools by what the team already runs. Defaults when nothing exists: pytest or Vitest (unit), Playwright (browser E2E), k6 (load), Pact (consumer contracts).
7. Set entry and exit criteria with numbers. Defaults (adjust and label as judgment): entry = build green on CI, environment smoke passes; exit = 0 open Critical/High defects, planned cases executed at 100% for P1 and 90% for P2, no failing P1 automation.
8. List the top 5 risks (use `risk-based-testing` for scoring if the user wants a register) with a mitigation and a test response each.
9. Add a schedule table tied to dates or sprint numbers, with a re-plan trigger such as "scope grows by more than 20%".
10. Keep to one page: if over about 600 words of plan, move detail to an appendix list rather than prose.

## Output

```markdown
# Test strategy: <feature/release>
Owner: | Version/date: | Status: Draft|Approved

## 1. Scope
In: ...  | Out (reason, accepted by): ...

## 2. Levels
| Level | Goal | Owner | Runs on | Target |
|---|---|---|---|---|

## 3. Environments and data
| Env | Purpose | Data | Mocked/real | Gaps |
|---|---|---|---|---|

## 4. Tools
| Need | Tool | Status (existing/new) |
|---|---|---|

## 5. Entry / exit criteria
Entry: ...   Exit: ...

## 6. Risks
| Risk | Mitigation | Test response |
|---|---|---|

## 7. Schedule
| Milestone | Date/Sprint | Dependency |
|---|---|---|

## 8. Assumptions and open questions
```

## Quality checks

- [ ] Every Out-of-scope item has a reason and an accepting owner.
- [ ] Entry and exit criteria contain numbers, not adjectives.
- [ ] Each level has an owner and a place it runs.
- [ ] Every environment gap appears in the risk table.
- [ ] Tools listed are ones the team has or an explicit "new" with a reason.
- [ ] Assumptions are labelled `Assumption:`.

## Pitfalls

- Copying a generic template of 20 sections. Only keep sections that change a decision.
- Listing "automation" as a level. Automation is a method; levels are unit, integration, contract, E2E, non-functional.
- Exit criteria that cannot fail, such as "testing complete".

## References

- [levels-and-criteria](references/levels-and-criteria.md): open when picking test levels or writing entry/exit criteria.
