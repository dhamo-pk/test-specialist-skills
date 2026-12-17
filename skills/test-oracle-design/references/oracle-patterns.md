# Oracle patterns

## Reference implementation (differential)

```python
import pytest

@pytest.mark.parametrize("amount", [0, 1, 99, 100, 10_000])
def test_new_tax_matches_legacy(amount):
    assert new_tax(amount) == pytest.approx(legacy_tax(amount), abs=0.005)
```

Use when migrating or refactoring. Log any approved differences with a reason.

## Invariant

```python
def test_cart_total_equals_sum_of_lines(cart):
    assert cart.total == sum(l.qty * l.unit_price for l in cart.lines) - cart.discount
```

Common invariants: totals equal sum of parts, output sorted, no duplicates, count in equals count out, balances never negative, permission set only shrinks on revoke.

## Metamorphic relation

Exact output unknown, but a transformation of the input predicts a change.

| Domain | Relation |
|--------|----------|
| Search | Adding a filter never increases the result count |
| Search | Reordering query terms returns the same result set |
| Sort | Sorting a sorted list changes nothing |
| Pricing | Doubling quantity doubles the line total (no tiers) |
| Currency | Convert A to B to A returns the original within rounding |
| Image resize | Resize then OCR gives the same text within an edit distance |
| ML classifier | Adding irrelevant whitespace does not change the label |

```python
def test_filter_never_adds_results(search):
    base = set(search("shoes"))
    filtered = set(search("shoes", color="red"))
    assert filtered <= base
```

## Round trip

```python
def test_serialize_roundtrip(order):
    assert parse(serialize(order)) == order
```

Also check the other direction when the format has a canonical form: `serialize(parse(text)) == normalize(text)`.

## Controlling nondeterminism

| Source | Control |
|--------|---------|
| Time | Inject a clock; freeze with `freezegun` (Python) or `vi.useFakeTimers()` (Vitest) |
| Randomness | Seed: `random.seed(1234)`; log the seed in the failure message |
| Ordering | Sort before comparing, or compare as sets or multisets |
| IDs/timestamps | Replace with placeholders before snapshot compare |
| Concurrency | Assert on final state or invariants, not on interleaving |

## Statistical oracle

```python
import statistics

def test_classifier_accuracy():
    scores = [run_once(seed) for seed in range(30)]
    mean = statistics.mean(scores)
    low = mean - 2 * statistics.stdev(scores) / len(scores) ** 0.5
    assert low >= 0.90, f"accuracy lower bound {low:.3f} below 0.90"
```

State N, the tolerance and the acceptance rule in the test name or docstring.

## Golden file

1. Generate the output once and review it line by line.
2. Store it under version control with the approver in the commit message.
3. On change, diff, explain, and re-approve; never regenerate blindly in CI.
