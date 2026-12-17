# Properties catalog

| Property | Statement | Typical targets |
|----------|-----------|-----------------|
| Round trip | `decode(encode(x)) == x` | JSON, protobuf, URL encoding, DB mapping |
| Invariant | A fact holds before and after | Sort keeps length and elements; totals equal sum |
| Idempotence | `f(f(x)) == f(x)` | Normalize, dedupe, format, upsert |
| Commutativity | `f(a, b) == f(b, a)` | Merge, set union, sum |
| Associativity | `f(f(a,b),c) == f(a,f(b,c))` | Combine, concat, reduce |
| Oracle comparison | Fast version equals slow simple version | Optimized algorithms, rewrites |
| Monotonicity | More input never gives less output | Filters, pricing tiers |
| No crash | Any input gives a handled result, not an exception | Parsers, validators |
| Inverse pair | `undo(do(x)) == x` | Reversible operations |

## Hypothesis

```python
from hypothesis import given, strategies as st, example, settings, assume

# Round trip
@given(st.dictionaries(st.text(), st.integers()))
def test_json_roundtrip(d):
    assert json.loads(json.dumps(d)) == d

# Oracle comparison
@given(st.lists(st.integers()))
def test_fast_sort_matches_builtin(xs):
    assert fast_sort(xs) == sorted(xs)

# Composite strategy for valid domain objects
@st.composite
def orders(draw):
    n = draw(st.integers(1, 5))
    lines = draw(st.lists(st.tuples(st.integers(1, 9), st.decimals(0, 100, places=2)), min_size=n, max_size=n))
    return Order(lines=lines)

@given(orders())
def test_total_is_sum(o):
    assert o.total == sum(q * p for q, p in o.lines)

# Reproduce
# pytest --hypothesis-seed=12345
```

Stateful:

```python
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant

class StackMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__(); self.s = Stack(); self.model = []
    @rule(x=st.integers())
    def push(self, x): self.s.push(x); self.model.append(x)
    @rule()
    def pop(self):
        if self.model: assert self.s.pop() == self.model.pop()
    @invariant()
    def sizes_match(self): assert len(self.s) == len(self.model)

TestStack = StackMachine.TestCase
```

## fast-check

```ts
import fc from "fast-check";

// Idempotence
fc.assert(fc.property(fc.string(), (s) => normalize(normalize(s)) === normalize(s)));

// Record generator
const user = fc.record({ id: fc.uuid(), age: fc.integer({ min: 0, max: 120 }) });
fc.assert(fc.property(user, (u) => validate(u).ok));

// Reproduce a failure: use the reported seed and path
fc.assert(fc.property(fc.array(fc.integer()), (xs) => isSorted(sortAsc(xs))), { seed: 1234, path: "0:1", numRuns: 500 });
```

Model-based:

```ts
fc.assert(fc.property(fc.commands([PushCommand(), PopCommand()]), (cmds) => {
  fc.modelRun(() => ({ model: { items: [] }, real: new Stack() }), cmds);
}));
```

## Generator recipes

| Need | Hypothesis | fast-check |
|------|-----------|------------|
| Bounded int | `st.integers(0, 100)` | `fc.integer({min:0,max:100})` |
| Safe text | `st.text(alphabet=st.characters(blacklist_categories=("Cs",)))` | `fc.string()` |
| Email-like | `st.emails()` | `fc.emailAddress()` |
| Dates | `st.datetimes(timezones=st.timezones())` | `fc.date()` |
| Pick from list | `st.sampled_from(vals)` | `fc.constantFrom(...vals)` |
| Recursive data | `st.recursive(base, extend)` | `fc.letrec` |

## Shrinking notes

- Shrinking moves toward smaller numbers, shorter lists, simpler strings. A generator built with `map` still shrinks; one built with `flatmap` shrinks less well.
- If the shrunk case is not minimal, check for a `filter` or a stateful dependency in the generator.
