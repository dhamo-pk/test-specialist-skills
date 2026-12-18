---
name: ci-test-optimization
description: Analyze, speed up and right-size CI test pipelines by measuring durations and queue time, balancing the test pyramid, sharding, caching, ordering fail-fast, splitting PR from nightly runs, designing merge gates and budgeting CI minutes. Use when CI is slow or expensive, or when asked what should block a merge.
---

# CI Test Optimization

Cut pipeline time and cost without losing defect detection: measure first, change one lever at a time, and prove the gate still catches what it should.

## When to use

- PR feedback takes longer than about 10 minutes (default target).
- CI minutes or runner cost is over budget.
- Defining or revising what blocks a merge.

Not for: choosing tests for one change (use `regression-test-selection`), fixing intermittent failures (use `flaky-test-triage`), or judging test quality (use `test-suite-review`).

## Inputs to gather

- CI platform and config files; recent run history (last 50-100 runs on the main branch and PRs).
- Per-job and per-test durations, queue or wait time, cache hit rate, rerun rate.
- Monthly minute budget and cost per minute. Missing: state `Assumption:` target of 500 minutes per month for a small team and flag it for confirmation.
- Current gate: which checks are required before merge.

## Workflow

1. **Measure before touching anything.** Break wall-clock into queue, setup (checkout, install, build), test execution, teardown, and artifact upload. With GitHub Actions: `gh run list --limit 100 --json databaseId,conclusion,createdAt,updatedAt` then `gh run view <id> --json jobs` for per-job times. Get per-test timings from the runner (`pytest --durations=50`, `jest --json`, JUnit XML `time` attributes).
2. **Find the critical path.** Jobs run in parallel, so only the longest chain matters. Optimise the slowest job on that chain; improving others changes nothing for wall-clock but does for cost.
3. **Apply levers in this order** (cheapest and safest first):
   1. Cancel superseded runs (`concurrency` with `cancel-in-progress: true`) and skip docs-only changes with `paths-ignore`.
   2. Cache dependencies and build outputs keyed on the lockfile hash; track hit rate, target above 90%.
   3. Fail fast: run lint, type check and unit tests first (under 2 minutes), then integration, then E2E; stop the pipeline on first failing stage.
   4. Shard long suites to equal time, not equal file count: use recorded durations (`pytest-split`, `jest --shard=1/4`, `playwright test --shard=1/4`). Stop adding shards when setup time per shard exceeds a third of its run time.
   5. Fix the slowest 10 tests (the top 10 usually hold 30-50% of runtime).
   6. Move tests down the pyramid: a UI test that checks logic belongs in a unit or API test. Target shape: most tests at unit level, fewer at integration or API, and E2E only on critical journeys.
   7. Split lanes: PR lane (fast, deterministic, under 10 min), merge-queue or main lane (integration and smoke), nightly (full suite, slow, cross-browser, performance).
4. **Design the gate.** Block merge on: build, lint, type check, unit, integration for touched areas, and a small E2E smoke. Do not block on: flaky or quarantined tests, performance or visual suites (alert instead), and anything with over 1% false-failure rate. Each required check needs an owner.
5. **Budget minutes.** Minutes = runs per month x jobs x minutes per job x runner multiplier (macOS and Windows cost more than Linux; check the provider's current rates). Compare to budget; spend on the PR lane first.
6. **Verify no coverage was lost.** Compare test count and coverage before and after; run a deliberately injected bug through the new lane to confirm it fails the PR.
7. **Record results** and set a regression alarm (for example a PR lane p90 above 12 minutes opens an issue).

## Output

```markdown
# CI optimization report: <repo>, <date>
## Baseline
| Lane | Runs/month | Wall p50 | Wall p90 | Queue p50 | Minutes/month | Rerun % |
|---|---|---|---|---|---|---|
## Critical path
| Job | Minutes | Share |
|---|---|---|
## Changes
| # | Lever | Expected saving | Measured saving | Risk |
|---|---|---|---|---|
## Gate design
| Check | Blocks merge | Owner | Max duration |
|---|---|---|---|
## After
Wall p90 x -> y, minutes/month x -> y, tests run x -> y
```

Workflow fragments:

```yaml
concurrency: { group: ci-${{ github.ref }}, cancel-in-progress: true }
on: { pull_request: { paths-ignore: ['docs/**', '**.md'] } }
jobs:
  e2e:
    strategy: { matrix: { shard: [1, 2, 3, 4] } }
    steps:
      - run: npx playwright test --shard=${{ matrix.shard }}/4
```

## Quality checks

- [ ] Baseline numbers exist before any change, and after-numbers use the same method.
- [ ] Each change names the lever, expected and measured saving.
- [ ] Shards are balanced by duration and per-shard setup cost was checked.
- [ ] Required checks are deterministic; flaky ones do not block.
- [ ] An injected failure confirmed the faster lane still catches defects.
- [ ] Minute budget math is shown.

## Pitfalls

- Sharding a suite with a 4-minute install: you pay the install N times. Cache or prebuild an image first.
- Skipping tests by path without a nightly full run; mapping errors then go unnoticed.
- Retrying failed jobs automatically hides flake rate and burns minutes.

## References

- [references/pipeline-recipes.md](references/pipeline-recipes.md): open when you need caching, sharding, timing-extraction, or merge-queue configuration snippets.
