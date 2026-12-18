---
name: data-migration-validation
description: Prove a data migration is complete and correct using row counts, checksums, keyed sample diffs, referential integrity, type and timezone checks, and a reconciliation report with a rehearsed rollback. Use when moving data between databases, schemas, systems or versions, or when asked to sign off a cutover.
---

# Data Migration Validation

Produce evidence that every source record arrived once, unchanged where no change was intended and transformed to the mapping spec where it was, before and after cutover.

## When to use

- Moving data between databases, engines, schemas, clouds or tenants.
- A schema change rewrites existing rows (type change, split or merge columns).
- Sign-off is needed for a cutover or a rollback decision.

Not for: ongoing pipeline quality rules (use `data-pipeline-testing`), building test datasets (use `test-data-design`), or outage recovery drills (use `resilience-testing`).

## Inputs to gather

- Source and target connection details (by name, never paste credentials), table list, and the mapping document: source column, target column, transformation.
- Business keys per table. Missing: state `Assumption:` primary key is the business key, and flag tables without a key.
- Cutover window, whether the source stays writable (needs delta handling), and the rollback trigger.
- Volume per table. Over 100 million rows: use partition-level checksums, not full row diffs.

## Workflow

1. **Inventory and map.** One row per table and column with the transformation rule. Unmapped columns are a finding, not a skip.
2. **Pre-migration baseline** on the source, saved to a file: row count, `COUNT(DISTINCT key)`, null count per column, min/max of dates and numerics, sum of money columns.
3. **Dry-run** into a non-prod target with production-sized data (masked per `test-data-design`). Time it; extrapolate to the cutover window.
4. **Compare counts** per table, per partition (day or key range). Any difference is a failure until explained (filtered rows must match a documented rule).
5. **Compare content.** Under 10M rows: hash each row and diff by key. Larger: hash per partition, then drill into mismatching partitions only.
6. **Sample with keyed diffs** for transformed columns: 1000 random keys plus all boundary keys (min, max, nulls, longest string, special characters, leap day). Compare after applying the mapping rule independently, not by re-running the migration code.
7. **Check conversions:** types (precision loss on decimal or float, integer overflow), encoding (UTF-8 vs Latin-1, emoji, trailing spaces, case), timezones (store UTC; compare instants, not strings; test around DST), null vs empty string, boolean representations.
8. **Check integrity on the target:** orphan foreign keys, duplicate business keys, constraint and index presence, sequences set above max id, row-level security and grants carried over.
9. **Verify behaviour:** run a handful of read-only application queries and reports on both sides and compare results.
10. **Delta and cutover:** for a writable source, compare changes since the baseline (updated_at or CDC log) and re-run steps 4-5 after the final sync.
11. **Rehearse rollback** in non-prod: restore or repoint, then re-run the baseline comparison. A rollback never rehearsed counts as not available.

## Output

```markdown
# Migration validation: <source> to <target>, <date>
## Scope and mapping coverage (tables, columns, unmapped)
## Reconciliation
| Table | Source rows | Target rows | Diff | Hash match | Explained by rule |
|---|---|---|---|---|---|
## Content diffs
| Table | Column | Keys sampled | Mismatches | Example key | Cause |
|---|---|---|---|---|---|
## Conversion checks (types, encoding, timezone, nulls)
## Integrity checks (orphans, duplicates, constraints, sequences)
## Dry-run timing vs cutover window
## Rollback rehearsal result
## Decision: go | no-go | go with conditions
```

Row hash example (Postgres): `SELECT id, md5(concat_ws('|', id, coalesce(email,'~null~'), to_char(created_at at time zone 'UTC','YYYY-MM-DD"T"HH24:MI:SS.US'))) FROM users;` Use a sentinel for null so null and empty string hash differently, and run the same expression logic on both sides.

## Quality checks

- [ ] Every table in scope has a count comparison and either a hash or sample comparison.
- [ ] Every non-zero difference has a cause or an open finding.
- [ ] Sample included boundary keys, not only random ones.
- [ ] Timezone and null handling were tested explicitly.
- [ ] Rollback was rehearsed, with timing.
- [ ] Decision states conditions and a named approver.

## Pitfalls

- Comparing counts only: swapped or truncated values pass. Add hashes.
- Using the migration code's own transformation as the oracle. Write the expectation independently.
- Floating-point sums differ in the last digit across engines. Compare money as integers of minor units or rounded decimals, and state the tolerance.
- Comparing while the source still changes. Freeze or compare against a snapshot with a recorded timestamp.

## References

- [references/validation-queries.md](references/validation-queries.md): open when you need ready SQL for counts, orphans, duplicates, partition checksums, or a Python keyed-diff script.
