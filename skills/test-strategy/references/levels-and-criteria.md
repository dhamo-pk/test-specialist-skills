# Levels and criteria

## Level selection

| Level | Use when | Speed target | Owner | Runs |
|-------|----------|--------------|-------|------|
| Unit | Pure logic, branching, calculations | under 50 ms each | developer | every commit |
| Integration | Code plus real DB, queue or filesystem | under 2 s each | developer | PR |
| Contract | Two services or a public API with other consumers | under 1 s each | both teams | PR |
| API | Business flows through HTTP without UI | under 5 s each | QA or dev | PR or nightly |
| E2E | Critical user journeys across the stack | under 60 s each | QA | nightly, smoke on PR |
| Non-functional | Load, security, accessibility, resilience | varies | specialist | release or scheduled |
| Exploratory | New or risky areas, unclear specs | time-boxed 60-90 min | QA | per feature |

Rule of thumb for E2E: cover journeys that earn money or hold the most risk, usually 5 to 15 of them. Everything else belongs lower.

## Environment checklist

- Parity with prod: version, config flags, data volume class.
- Isolation: can two runs collide on the same data?
- Reset: how long to return to a known state?
- Third parties: sandbox, mock or recorded response?
- Access: who can deploy, who can read logs?

## Entry criteria (defaults, label as judgment)

- Build passes CI with unit and contract suites.
- Deployed to the target environment and the smoke set passes.
- Test data loaded and verified.
- Requirements reviewed, no open High questions.

## Exit criteria (defaults, label as judgment)

| Measure | Default |
|---------|---------|
| Open Critical/High defects | 0 |
| P1 cases executed and passed | 100% |
| P2 cases executed | at least 90% |
| Automation pass rate on release candidate | at least 98% with every failure explained |
| Known Medium/Low defects | listed with owner and decision |
| Non-functional targets | met or waiver signed |

## Re-plan triggers

- Scope grows by more than 20%.
- Environment unavailable for more than 2 working days.
- Defect find rate not falling for 3 consecutive test cycles.
