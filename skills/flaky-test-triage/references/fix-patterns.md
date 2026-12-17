# Fix patterns by class

## Timing: wait on a condition, not a duration

Bad and good in Playwright:

```ts
await page.waitForTimeout(3000);                       // bad
await expect(page.getByRole('status')).toHaveText('Saved');   // good, auto-retries to the timeout
```

Polling helper in pytest:

```python
import time

def wait_until(pred, timeout=5.0, interval=0.05):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if pred():
            return
        time.sleep(interval)
    raise AssertionError("condition not met in %.1fs" % timeout)
```

## Order dependence: find the polluter

```bash
pytest -p randomly -p no:cacheprovider -x        # note the seed from the header
pytest -p randomly -p "randomly_seed=1234"       # replay
pytest --lf --co -q                               # list last failures
```

Bisect: run the failing test after half of the earlier tests, then halve again until one polluter remains. Typical culprits: module-level caches, monkeypatches not undone, environment variables, singletons, leftover files.

## Shared state in parallel

| Resource | Isolation |
|---|---|
| Database rows | Unique ids per test, or a schema per worker (`schema_${WORKER_INDEX}`) |
| Files | `tmp_path` fixture or `mkdtemp` |
| Ports | Bind port 0, read the assigned port |
| Browser storage | New context per test |
| Queues, topics | Name with a random suffix, delete in teardown |

## Time, locale, randomness

```python
# freeze time
from freezegun import freeze_time
@freeze_time("2026-03-14 23:59:58")
def test_rollover(): ...
```

Set `TZ=UTC` and a fixed locale in CI. Seed random generators and print the seed.

## External dependency

Stub at the network boundary (MSW, WireMock, responses, VCR-style recordings). Keep one scheduled test against the real service, outside the merge gate.

## Quarantine record

| Test id | Class | Issue | Owner | Quarantined on | Expires | Runs in |
|---|---|---|---|---|---|---|
| | | | | | | non-blocking job |

## Flake rate query (CI results table)

```sql
SELECT test_id,
       count(*) FILTER (WHERE first_attempt = 'fail' AND final = 'pass') AS flaky_runs,
       count(*) AS runs,
       round(100.0 * count(*) FILTER (WHERE first_attempt = 'fail' AND final = 'pass') / count(*), 2) AS flake_pct
FROM test_results WHERE run_date > now() - interval '7 days'
GROUP BY 1 HAVING count(*) FILTER (WHERE first_attempt = 'fail' AND final = 'pass') > 0
ORDER BY flake_pct DESC LIMIT 10;
```
