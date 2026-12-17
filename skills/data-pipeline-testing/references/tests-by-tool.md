# Pipeline tests by tool

## dbt schema tests (models/schema.yml)

```yaml
version: 2
models:
  - name: fct_orders
    description: One row per order
    tests:
      - dbt_utils.unique_combination_of_columns:
          combination_of_columns: [order_id]
    columns:
      - name: order_id
        tests: [not_null, unique]
      - name: customer_id
        tests:
          - not_null
          - relationships: { to: ref('dim_customers'), field: customer_id }
      - name: status
        tests:
          - accepted_values: { values: ['new', 'paid', 'shipped', 'cancelled'] }
      - name: total_cents
        tests:
          - dbt_utils.accepted_range: { min_value: 0, inclusive: true }
sources:
  - name: shop
    tables:
      - name: orders
        loaded_at_field: _loaded_at
        freshness:
          warn_after: { count: 6, period: hour }
          error_after: { count: 12, period: hour }
```

Run: `dbt test --select fct_orders` and `dbt source freshness`. Use `config: { severity: warn }` per test for non-blocking rules.

## dbt singular test (consistency)

`tests/assert_order_total_matches_lines.sql` returns failing rows:

```sql
select o.order_id
from {{ ref('fct_orders') }} o
join (select order_id, sum(line_cents) as s from {{ ref('fct_order_lines') }} group by 1) l using (order_id)
where abs(o.total_cents - l.s) > 1
```

## dbt unit test (dbt 1.8+)

```yaml
unit_tests:
  - name: dedupe_keeps_latest_event
    model: stg_orders
    given:
      - input: source('shop', 'orders')
        rows:
          - { order_id: 1, status: new,  updated_at: '2026-01-01 10:00:00' }
          - { order_id: 1, status: paid, updated_at: '2026-01-01 10:05:00' }
    expect:
      rows:
        - { order_id: 1, status: paid }
```

## Great Expectations (Python)

```python
import great_expectations as gx

context = gx.get_context()
batch = context.data_sources.pandas_default.read_parquet("out/orders.parquet")

checks = [
    gx.expectations.ExpectColumnValuesToNotBeNull(column="order_id"),
    gx.expectations.ExpectColumnValuesToBeUnique(column="order_id"),
    gx.expectations.ExpectColumnValuesToBeBetween(column="total_cents", min_value=0),
    gx.expectations.ExpectTableRowCountToBeBetween(min_value=9000, max_value=12000),
]
failed = [c for c in checks if not batch.validate(c).success]
assert not failed, f"quality checks failed: {failed}"
```

API names move between releases; confirm against the installed version.

## Plain SQL assertions (any warehouse)

```sql
-- duplicate check at grain: expect 0 rows
select order_id, count(*) from fct_orders group by 1 having count(*) > 1;
-- freshness: expect lag under 120 minutes
select extract(epoch from (now() - max(event_time))) / 60 as lag_min from fct_orders;
-- idempotency: run twice, compare
select count(*), sum(total_cents) from fct_orders where order_date = '2026-01-01';
```

## Scenario fixtures for streaming

| Scenario | Send | Expect |
|---|---|---|
| Duplicate | Same event id twice | One output row |
| Late | Event time older than watermark | Per design: correction row or dead-letter record with reason |
| Out of order | v3 then v2 | State equals v3 |
| Poison message | Malformed payload | Dead-letter, pipeline continues, alert fires |
| Replay | Reprocess last 24 h | Output unchanged |
