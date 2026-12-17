# Validation queries and scripts

SQL is ANSI-leaning; adjust function names per engine.

## Counts and aggregates (run on both sides, save output)

```sql
SELECT count(*) AS n, count(DISTINCT id) AS n_keys,
       sum(CASE WHEN email IS NULL THEN 1 ELSE 0 END) AS email_nulls,
       min(created_at) AS min_ts, max(created_at) AS max_ts,
       sum(amount_cents) AS sum_amount
FROM orders;
```

## Per-partition counts and checksum

```sql
SELECT date_trunc('day', created_at) AS part, count(*) AS n,
       sum(('x' || substr(md5(id::text || '|' || coalesce(status,'~null~')), 1, 8))::bit(32)::bigint) AS chk
FROM orders GROUP BY 1 ORDER BY 1;
```

Compare the two result sets; drill into partitions where `n` or `chk` differ. Summed truncated hashes are order independent; collisions are possible but unlikely, so confirm mismatches with row-level diff.

## Orphans and duplicates (target)

```sql
SELECT o.id FROM orders o LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL;   -- expect 0
SELECT email, count(*) FROM users GROUP BY email HAVING count(*) > 1;                         -- expect 0 if unique
SELECT setval_check.* FROM (SELECT max(id) AS max_id, (SELECT last_value FROM orders_id_seq) AS seq FROM orders) setval_check
WHERE seq < max_id;                                                                            -- expect 0 rows
```

## Python keyed diff

```python
import hashlib, random

def row_hash(row, cols):
    parts = ['~null~' if row[c] is None else str(row[c]).strip() for c in cols]
    return hashlib.sha256('|'.join(parts).encode()).hexdigest()

def keyed_diff(src_rows, dst_rows, key, cols, sample=1000, seed=42):
    src = {r[key]: r for r in src_rows}
    dst = {r[key]: r for r in dst_rows}
    keys = sorted(src)
    random.Random(seed).shuffle(keys)
    # always include boundary keys
    chosen = set(keys[:sample]) | {keys[0], keys[-1]}
    out = {'missing': [], 'mismatch': []}
    for k in chosen:
        if k not in dst:
            out['missing'].append(k)
        elif row_hash(src[k], cols) != row_hash(dst[k], cols):
            out['mismatch'].append(k)
    out['extra'] = sorted(set(dst) - set(src))[:50]
    return out
```

For transformed columns, replace `src[k]` with the independently computed expected row before hashing.

## Boundary data checklist

| Area | Cases |
|---|---|
| Strings | empty, only spaces, 4-byte emoji, accents, max length, trailing newline, SQL quote characters |
| Numbers | 0, negative, max int, 19-digit decimal, 0.1 + 0.2 style floats |
| Dates | epoch, 9999-12-31, leap day, DST change instant, null date, midnight UTC vs local |
| Booleans | null, 0/1, 'Y'/'N', 'true'/'false' |
| Keys | gaps, reused after delete, composite, case-different duplicates |

## Cutover rollback rehearsal log

| Step | Command or action | Planned min | Actual min | Result |
|---|---|---|---|---|
| Stop writes | | | | |
| Final sync | | | | |
| Repoint app | | | | |
| Rollback repoint | | | | |
| Post-rollback baseline compare | | | | |
