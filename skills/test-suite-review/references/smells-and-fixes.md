# Test smells with fixes

## Cannot fail: asserting the mock

Before:

```python
def test_total(mocker):
    mocker.patch("shop.calc_total", return_value=100)
    assert shop.calc_total(cart) == 100          # tests the mock
```

After: call the real function with a real cart.

```python
def test_total_sums_lines_and_applies_discount():
    cart = Cart([Line(price=60, qty=1), Line(price=50, qty=1)], discount_pct=10)
    assert shop.calc_total(cart) == 99
```

## Cannot fail: swallowed exception

```js
// before
try { await service.save(bad); } catch (e) { console.log(e); }
// after
await expect(service.save(bad)).rejects.toThrow(/invalid email/);
```

## Weak assertion

```python
assert result                      # passes for any non-empty value
assert result == {"status": "paid", "total_cents": 9900}
```

## Implementation coupling

```js
// before: breaks when the helper is renamed
expect(repo._buildQuery).toHaveBeenCalledWith('users', { active: true });
// after: assert the outcome
expect(await repo.findActive()).toEqual([alice]);
```

## Over-mocking

Replace a mocked repository with an in-memory database or a containerised real one (Testcontainers) for repository tests; keep the mock for the payment gateway.

## Logic in tests

```python
for item in items:
    if item.vip:
        assert item.discount == 10
```

Replace with `pytest.mark.parametrize` so each case is its own named test.

## Slow tests

| Cause | Fix |
|---|---|
| `sleep(2)` | wait on condition or inject a fake clock |
| DB recreated per test | create once per session, roll back per test |
| Real HTTP calls | stub at the boundary |

Find them: `pytest --durations=20`, `vitest run --reporter=verbose`, `jest --verbose`.

## Mutation tool setup

Stryker (`stryker.conf.json`):

```json
{ "mutate": ["src/billing/**/*.ts"], "testRunner": "vitest", "reporters": ["clear-text", "html"],
  "thresholds": { "high": 80, "low": 70, "break": 60 }, "incremental": true }
```

mutmut (`setup.cfg`):

```ini
[mutmut]
paths_to_mutate=src/billing/
tests_dir=tests/
```

Inspect one survivor: `mutmut show 17`.

PIT: add `<mutationThreshold>70</mutationThreshold>` to the plugin config to fail the build below 70.

## Equivalent mutant examples

- `i < n` changed to `i != n` in a loop where `i` always increments by 1 from below `n`.
- Changing a log message or a cache size that does not alter results.
Note them as equivalent and exclude them from the score discussion.

## Review matrix (one row per test file)

| File | Tests | Assertions per test (avg) | Mocks per test (avg) | Slowest test ms | Findings |
|---|---|---|---|---|---|
