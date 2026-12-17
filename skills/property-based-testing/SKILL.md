---
name: property-based-testing
description: Write property-based tests with Hypothesis (Python) or fast-check (TypeScript) using properties such as round-trip, invariants, idempotence, commutativity and oracle comparison, plus generators, shrinking and seed reproduction. Use when example-based tests miss edge cases, when testing parsers, serializers, pure functions or state machines, or when a failure needs a minimal reproduction.
---

# Property-Based Testing

Replace hand-picked examples with a stated rule and generated inputs, so the framework finds and shrinks the failing case for you.

## When to use

- Pure functions, parsers, encoders, data transforms, sorting, pricing math.
- Code with large input spaces where examples feel arbitrary.
- Stateful objects where sequences of operations matter.

Not for: choosing the expected value of one case (`test-oracle-design`), designing partitions and boundaries by hand (`test-design-techniques`), or UI and network flows (`ui-e2e-testing`).

## Inputs to gather

- The function or API, its input types and documented constraints.
- Rules the code must obey (from spec, docs or domain). If none are written, state `Assumption: <property>` and confirm it with the owner before adding it as a test.
- The language and runner: pytest with Hypothesis, or Vitest/Jest with fast-check.

## Workflow

1. Write properties in words first: "for all valid X, <statement>". Pick from [properties-catalog](references/properties-catalog.md).
2. Build the narrowest generator that matches valid inputs. Use built-in strategies, then `map`, `filter` (sparingly), `builds`, `composite`. Prefer constructing valid data over filtering, since filters that reject more than about 50% make tests slow and trigger health-check failures.
3. Write the test with the property as the assertion. Keep one property per test.
4. Run with defaults (Hypothesis 100 examples, fast-check 100 runs). Raise to 500-1000 in nightly CI, never in the PR loop.
5. On failure, read the shrunk counterexample. It is the smallest failing input. Reproduce it first as a plain example test (`@example` or a normal test), then fix the code.
6. Pin regressions: add `@example(...)` in Hypothesis or `examples: [[...]]` in fast-check for every counterexample found.
7. Make runs reproducible: print the seed (`--hypothesis-seed=N`, fast-check `seed` and `path` from the failure report) in CI logs. Commit Hypothesis `.hypothesis/` only if the team wants a shared example database; default is not to.
8. For stateful systems, model operations as rules and check invariants after each (Hypothesis `RuleBasedStateMachine`, fast-check `fc.commands`).
9. Keep the test fast: a property under 200 ms per example set at default settings; if slower, narrow the generator or reduce `max_examples` locally with a comment.

## Output

Hypothesis skeleton:

```python
from hypothesis import given, strategies as st, example, settings

@given(st.lists(st.integers()))
@example([])
def test_sort_idempotent(xs):
    once = sorted(xs)
    assert sorted(once) == once
```

fast-check skeleton:

```ts
import fc from "fast-check";
import { test, expect } from "vitest";

test("roundtrip", () => {
  fc.assert(fc.property(fc.string(), (s) => decode(encode(s)) === s));
});
```

Deliver: the property list (name, statement in words, generator), the test file, and a note of the seed or counterexample for any failure found.

## Quality checks

- [ ] Each test states one property in words in its name or docstring.
- [ ] Generator produces only valid inputs (or invalid ones on purpose, labelled).
- [ ] The assertion is not a copy of the implementation.
- [ ] Every counterexample found is pinned as an explicit example.
- [ ] Time, randomness and I/O are controlled; the test is deterministic for a given seed.
- [ ] Filter rejection rate is low; no health-check suppression without a reason.

## Pitfalls

- Using `assume()` or `filter` to throw away most inputs. Build valid data directly.
- Properties that are too weak (`len(result) >= 0`). Mutate the code once to prove the test can fail.
- Generating unbounded sizes. Set `max_size` or `max_length`.
- Floats: NaN and inf appear by default. Exclude them (`allow_nan=False`) only if the spec says so, otherwise test them.
- Hypothesis deadline errors from a slow first call: fix the setup, do not disable the deadline blindly.

## References

- [properties-catalog](references/properties-catalog.md): open for property patterns with examples in both libraries and generator recipes.
