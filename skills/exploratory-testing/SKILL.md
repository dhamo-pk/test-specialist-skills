---
name: exploratory-testing
description: Plan and run time-boxed exploratory testing sessions with written charters, heuristics, live notes and a debrief. Use when a feature has no scripted tests yet, when scripted tests pass but something feels wrong, or when asked to explore, bash or tour an application.
---

# Exploratory Testing

Turn open-ended "have a look at it" requests into chartered, time-boxed sessions that produce bugs, questions and follow-up charters.

## When to use

- A new or changed feature needs fast learning before scripts exist.
- Scripted tests are green but risk remains in integrations, state or usability.
- You are asked to "explore", "poke at" or "bash" something.

Not for: deriving formal cases from a specification (`test-design-techniques`), writing the final defect text (`bug-reporting`), or deciding what to test across a release (`risk-based-testing`).

## Inputs to gather

- Target: build, URL, environment, feature flags, test accounts. Never invent these; if missing, state `Assumption:` and continue.
- Time available. Default: one 60 minute session per charter.
- Known risks, recent changes, past defects in the area.
- Oracles: specification, previous version, competitor, user expectations, logs.

## Workflow

1. Write 2 to 5 charters using the formula: `Explore <target> with <resources/tools/data> to discover <information>`. One charter must be answerable in one session; if it needs more than 90 minutes, split it.
2. Time-box each session: 60 minutes default, allowed range 45 to 120. Split the time roughly 10% setup, 80% testing, 10% notes cleanup. Record the actual split.
3. Pick a heuristic per charter from [references/heuristics.md](references/heuristics.md): CRUD, boundaries, interruptions, configuration, data types, time, permissions. Name the tour in the session header.
4. Take notes while testing, not after. Use four tags: `BUG`, `QUESTION`, `IDEA`, `RISK`. One line each, with a timestamp and the exact input used.
5. When you find a bug, spend at most 5 minutes isolating it (reduce steps, try a second browser or account) then continue. Full write-ups happen in `bug-reporting` after the session.
6. Stop the session when the time-box ends or when 10 minutes pass with no new notes. Do not extend silently; propose a new charter instead.
7. Debrief within 15 minutes: bugs, questions, coverage (what was and was not touched), blockers, follow-up charters.
8. Rate confidence in the area as Low, Medium or High, with one sentence of evidence.

## Output

```markdown
## Session: <charter>
- Tester / date / build: 
- Time-box: 60 min (setup 6 / testing 48 / notes 6)
- Tour / heuristic: 

### Notes
| Time | Tag | Observation | Input / data used |
|------|-----|-------------|-------------------|

### Debrief
- Bugs (id or one-line title, severity guess):
- Questions for product / dev:
- Coverage: tested ... / not tested ...
- Blockers:
- Confidence: Low | Medium | High - reason
- Follow-up charters: 1. Explore ... with ... to discover ...
```

## Quality checks

- [ ] Every charter follows the three-part formula and names a concrete target.
- [ ] Each session has a stated time-box and the actual split.
- [ ] Every BUG note has the exact input so it can be reproduced.
- [ ] Coverage lists what was NOT tested, not only what was.
- [ ] At least one follow-up charter exists, or the debrief says why none is needed.
- [ ] No claim of "no bugs found" without the confidence rating.

## Pitfalls

- Wandering without a charter: if you leave it for more than 5 minutes, write a new charter for the detour.
- Notes written afterwards lose inputs. Keep a text file open during the session.
- Testing only the happy path of a tour. Each tour needs at least one hostile input (empty, oversized, wrong type).

## References

- [references/heuristics.md](references/heuristics.md): open when choosing tours, boundary values and interruption ideas for a charter.
