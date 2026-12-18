# Pipeline recipes (GitHub Actions flavoured; concepts carry to other CI)

## Dependency caching

```yaml
- uses: actions/setup-node@v4
  with: { node-version: 22, cache: npm }
- run: npm ci
```

Python: `actions/setup-python` with `cache: pip`. Gradle: `gradle/actions/setup-gradle`. Custom cache key on lockfile:

```yaml
- uses: actions/cache@v4
  with:
    path: ~/.cache/ms-playwright
    key: pw-${{ runner.os }}-${{ hashFiles('package-lock.json') }}
```

## Duration-balanced sharding

```bash
# pytest-split: record then use durations
pytest --store-durations --durations-path .test_durations
pytest --splits 4 --group ${SHARD} --durations-path .test_durations
```

Jest: `jest --shard=${SHARD}/4`. Playwright: `playwright test --shard=${SHARD}/4` and merge reports with `npx playwright merge-reports`. Refresh the durations file weekly.

## Extract the slowest tests

```bash
pytest --durations=20 -q
npx vitest run --reporter=json --outputFile=out.json && jq '[.testResults[].assertionResults[]|{n:.fullName,d:.duration}]|sort_by(-.d)|.[:20]' out.json
```

JUnit XML: `xmllint --xpath '//testcase/@time' results.xml`, or sort `testcase` by `time` in a short script.

## Pipeline durations from GitHub

```bash
gh run list --workflow ci.yml --branch main --limit 100 --json databaseId,createdAt,updatedAt,conclusion \
 | jq -r '.[] | [.databaseId, ((.updatedAt|fromdate)-(.createdAt|fromdate))] | @tsv' | sort -k2 -n | awk '{a[NR]=$2} END{print "p50",a[int(NR/2)],"p90",a[int(NR*0.9)]}'
 |---|---|---|---|---|---|---|
```

## Staged pipeline with fail-fast

```yaml
jobs:
  fast:    { runs-on: ubuntu-latest, steps: [ ... lint, typecheck, unit ... ] }
  integration: { needs: fast, runs-on: ubuntu-latest, steps: [ ... ] }
  e2e-smoke:   { needs: fast, runs-on: ubuntu-latest, steps: [ ... ] }
```

Use `needs` so expensive jobs never start when the cheap stage fails. Trade-off: a failure in `fast` hides E2E results until fixed; accept that for PRs.

## Lanes

| Lane | Trigger | Content | Target time | Blocks merge |
|---|---|---|---|---|
| PR | pull_request | lint, types, unit, impacted integration, E2E smoke | under 10 min | yes |
| Merge queue or main | push to main | full integration, API contract, smoke on deploy | under 20 min | rollback trigger |
| Nightly | schedule | full E2E, cross-browser, visual, performance baseline, mutation sample | under 2 h | alerts |

## Minute budget worksheet

| Job | Runs/month | Minutes each | Runner multiplier | Minutes/month |
|---|---|---|---|---|
| unit | | | 1 (Linux) | |
| e2e (per shard) | | | 1 | |
| mac build | | | check provider rate | |
| Total | | | | vs budget |

Estimate the multiplier from the provider's current pricing page; do not hardcode it from memory.

## Merge gate checklist

| Check | Required | Reason to exclude |
|---|---|---|
| Build, lint, types | yes | |
| Unit | yes | |
| Integration (impacted) | yes | |
| E2E smoke | yes | if flake rate over 1%, fix first |
| Full E2E | no (nightly) | too slow |
| Visual regression | no (review comment) | baseline noise |
| Performance | no (nightly alert) | environment variance |
| Coverage drop | optional, on changed lines only | whole-repo percentage punishes unrelated PRs |
