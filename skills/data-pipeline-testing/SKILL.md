---
name: data-pipeline-testing
description: Validate batch and streaming data pipelines for data quality, idempotent reruns, late and duplicate events, schema evolution, CDC ordering and backfills, with dbt tests or Great Expectations. Use when building or reviewing ETL, ELT or streaming jobs, or when a dashboard number is wrong and the pipeline is suspected.
---

# Data Pipeline Testing

Make a pipeline's promises explicit as executable checks: the data is complete, unique, valid, fresh and consistent, and rerunning or replaying it never changes the answer.

## When to use

- A new or changed transformation, model, job or stream consumer.
- Wrong or missing numbers downstream and the cause is unknown.
- Planning a backfill, replay or schema change.

Not for: one-time moves between systems (use `data-migration-validation`), designing fixtures for application tests (use `test-data-design`), or the root cause of a production failure (use `root-cause-analysis`).

## Inputs to gather

- Lineage: sources, transformations, outputs, and each output's consumer and owner.
- Grain of each output table ("one row per order per day") and its business key.
- Freshness expectation and delivery guarantee (at-least-once is the usual default; state `Assumption:` if unknown).
- Where the pipeline runs and whether a small production-shaped sample exists in non-prod.

## Workflow

1. **State the grain and key** for every output. A table without a stated grain cannot be tested for duplicates.
2. **Write quality rules** in five classes, each with a threshold:
   - completeness: not-null on required columns; row count within +/-20% of the trailing 7-day median (default, tune per table)
   - uniqueness: key unique at grain
   - validity: accepted values, ranges, formats, referential integrity to dimensions
   - freshness: newest event time within the agreed delay (default 2x the schedule interval)
   - consistency: totals reconcile with the source or an upstream table (sum of line items equals order total within a stated tolerance)
3. **Implement the rules** where the data lives (see reference): dbt tests for warehouse models, Great Expectations or SQL assertions for files and other stores. Set severity: `error` blocks publishing, `warn` alerts only. Default errors for key, not-null and referential checks.
4. **Unit-test transformations** with small inline inputs and expected outputs (dbt unit tests, or pytest on the SQL/function). Cover nulls, empty input, one-row input, and the grain edge (two events in the same second).
5. **Idempotency:** run the job twice for the same window; row counts and checksums must be identical. Prefer merge/upsert or partition overwrite over append.
6. **Late and duplicate events:** replay the same batch (duplicates must collapse by key), and send an event older than the watermark (it must be handled per the rule: accepted into a correction, or dead-lettered, never silently dropped).
7. **Out-of-order and CDC:** apply updates and deletes out of order using the source's sequence (LSN, version or updated_at); the final state must equal the in-order result. Check deletes become tombstones or soft deletes as designed.
8. **Schema evolution:** add a nullable column, add a required column, rename, widen a type, drop. For each, record whether the pipeline passes, fails loudly, or corrupts quietly. Only the first two are acceptable.
9. **Backfill:** run on a copy for one past window, compare with the original output for the overlap, confirm downstream jobs do not double count and the live run is paused or isolated.
10. **Failure handling:** kill the job mid-run; rerun must finish without manual cleanup, and partial output must not be visible to consumers.

## Output

```markdown
# Pipeline test plan: <pipeline>
## Grain and keys
| Output | Grain | Business key | Consumer | Owner |
|---|---|---|---|---|
## Quality rules
| Rule ID | Class | Table.column | Check | Threshold | Severity | Tool |
|---|---|---|---|---|---|---|
## Scenario tests
| Scenario | Input | Expected | Actual | Pass |
|---|---|---|---|---|
(idempotent rerun, duplicate batch, late event, out-of-order CDC, schema change, backfill, mid-run kill)
## Gaps and risks
```

## Quality checks

- [ ] Every output table has grain, key and at least one rule in each of the five classes, or a reason it is not applicable.
- [ ] Each rule has a numeric threshold and severity.
- [ ] Idempotent rerun was executed, not assumed.
- [ ] Late, duplicate and out-of-order cases each have an expected outcome.
- [ ] Schema change outcomes are loud or compatible, never silent.
- [ ] Checks run in the scheduler, not only once by hand.

## Pitfalls

- Testing only the final table: a duplicate introduced upstream is then blamed on the wrong step. Test at each layer boundary.
- Row-count thresholds that never fire because they are set at 90% off. Base them on observed variance.
- Event time vs processing time confusion: freshness on load time hides a stalled source.

## References

- [references/tests-by-tool.md](references/tests-by-tool.md): open when writing dbt tests, Great Expectations checks, or SQL assertions for the rules above.
