---
name: test-oracle-design
description: Decide how to know a test result is correct by choosing among specified values, reference implementations, invariants, metamorphic relations, round-trip checks and statistical oracles, balancing oracle strength against cost. Use when expected results are unclear, when output is computed or nondeterministic, or when tests pass but nobody trusts them.
---

# Test Oracle Design

Pick the strongest oracle you can afford for each behavior, and state what the oracle cannot catch.

## When to use

- A case has no obvious expected value (calculations, search ranking, ML output, generated documents).
- Tests assert only "no error" or "not null".
- Output varies run to run (timestamps, ordering, randomness, LLM text).

Not for: writing the cases around the oracle (`test-case-writing`), generating random inputs for invariants (`property-based-testing`), or scoring LLM outputs (`llm-evaluation-design`).

## Inputs to gather

- The behavior under test, its inputs and outputs, and any spec or documented examples.
- Existing trusted sources: older version, competitor, spreadsheet, legacy system, standard.
- Sources of nondeterminism: time, ordering, randomness, concurrency, external calls.
- If no trusted source exists, write `Assumption: <source>` and rate the oracle Weak. Never fabricate expected values.

## Workflow

1. For each behavior, list candidate oracles from the ladder below, strongest first.
2. Choose the first oracle you can build within the effort budget. Default budget: an oracle may cost at most about twice the effort of writing the case.
3. Remove nondeterminism before comparing: inject a fixed clock, seed the random generator, sort unordered collections, mask IDs and timestamps with placeholders.
4. Write the oracle as an executable check, not prose (see skeletons in [oracle-patterns](references/oracle-patterns.md)).
5. Combine a strong oracle on key cases with cheap invariants on all cases.
6. Record oracle strength: Strong (independent exact value), Medium (property or relation that rules out most errors), Weak (smoke or shape only).
7. Document the blind spot: the class of defects this oracle cannot see.
8. If two oracles disagree, investigate the oracle first: a wrong oracle produces false "failures".

### Oracle ladder

| Oracle | Use when | Cost | Blind spot |
|--------|----------|------|------------|
| Specified value | Spec or example gives exact result | Low | Spec errors |
| Reference implementation | Older version, simple slow version, spreadsheet | Medium | Shared bugs |
| Invariant | Rule always holds (sum of parts = total, sorted output) | Low | Wrong but valid output |
| Metamorphic relation | Exact output unknown, but input change predicts output change | Medium | Bugs preserved by the relation |
| Round-trip | Inverse exists (encode/decode, serialize/parse) | Low | Symmetric bugs |
| Statistical | Output random or model-based; compare distribution or score over N runs | High | Single-run defects |
| Human or golden review | Subjective output; approve once, then freeze | Medium | Drift when golden is re-approved blindly |

## Output

```markdown
# Oracle plan: <feature>
| Behavior | Oracle type | Strength | Check (executable) | Nondeterminism handled | Blind spot |
|---|---|---|---|---|---|
## Test data needed for oracles
## Assumptions
```

## Quality checks

- [ ] Each behavior has exactly one primary oracle and a stated strength.
- [ ] No check is only "no exception", "status 200" or "not null" unless labelled Weak.
- [ ] Time, randomness and ordering are controlled before comparison.
- [ ] Every statistical oracle states N, tolerance and acceptance rule.
- [ ] Reference implementations are independent of the code under test.
- [ ] Golden files have a named approver and a diff review step.

## Pitfalls

- Reimplementing the production logic in the test. It passes while sharing the bug. Use a different algorithm or data source.
- Snapshot tests approved without reading the diff. Require review notes on every update.
- Float equality. Use tolerance: `pytest.approx(expected, rel=1e-9)`.
- Statistical oracles with tiny N. Use at least 30 runs, and report the interval, not just the mean.

## References

- [oracle-patterns](references/oracle-patterns.md): open for code skeletons for each oracle type and a metamorphic relation catalog.
