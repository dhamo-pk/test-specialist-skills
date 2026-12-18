---
name: test-data-design
description: Decide what data each test needs and build it with factories, seeded synthetic generation, boundary and invalid values, realistic distributions, masking for PII and cleanup rules. Use when tests share fragile fixtures, need production-like data, touch personal data, or leave records behind.
---

# Test Data Design

Give every test exactly the data it needs, created by that test, safe to store and removed afterwards.

## When to use

- Tests fail because another test changed shared fixtures.
- A performance or migration test needs production-shaped volume.
- Anyone proposes copying production data into a lower environment.
- Environments fill up with leftover records.

Not for: choosing which inputs to test (use `test-design-techniques`), validating moved data (use `data-migration-validation`), or fixing flaky order-dependent tests (use `flaky-test-triage`).

## Inputs to gather

- The entities involved and their relationships, constraints and required fields (read the schema or API spec; never invent fields).
- Which test levels need data (unit, integration, E2E, performance) and the environment each runs in.
- Whether production data contains PII, payment or health data, and the applicable rules (GDPR, PCI, HIPAA). Missing: state `Assumption:` any real-person data is PII and must not be copied raw.
- Parallelism: do tests run concurrently against one database?

## Workflow

1. **List data needs per test** in a table: test, entities, states required (for example "order in status paid, 3 lines, one refunded"), volume, lifetime.
2. **Pick the creation strategy** by level:
   - unit: inline objects or builders, no database
   - integration: factory or builder creating rows inside the test, rolled back or truncated after
   - E2E: create through the public API or a seed endpoint, not by clicking the UI
   - performance: bulk-generate with a seed, load before the run
   Shared static fixtures are allowed only for read-only reference data (countries, currencies, plan catalogue).
3. **Write factories with safe defaults.** A factory returns a valid object with unique values (uuid or counter in emails and names) and accepts overrides only for fields the test cares about. Tests state the interesting field, nothing else.
4. **Make generation reproducible:** seed the generator (`Faker.seed(1234)`), log the seed on failure, and derive timestamps from an injected clock, not `now()`.
5. **Add boundary and invalid data** for each field from the constraints: min, max, min-1, max+1, empty, null, whitespace, unicode (accents, right-to-left, emoji), very long, SQL and HTML metacharacters, and leap day or DST dates. Keep these in a named catalogue the tests parametrise over.
6. **Shape volume realistically** for load and query tests: skewed distributions (a small share of customers own most orders, Zipf-like), realistic null rates, date spread over the retention window, and a size at least the production size of the largest table (default; state it).
7. **Handle PII.** Never copy production raw. Options in order of preference: synthetic generation; masked copy (irreversible substitution that keeps format and uniqueness); tokenisation with the key kept outside the test environment. Preserve referential integrity by masking deterministically per key (same input, same output within a run). Check the result for leftover real values (grep known emails and phone patterns).
8. **Control the lifecycle:** each test owns the records it creates, tags them (`test_run_id`), and removes them in teardown or by a scheduled sweeper (default: delete tagged data older than 24 h). Parallel tests use unique keys, never fixed ids.
9. **Document the catalogue:** where factories live, how to seed, how to reset, how to add a new state.

## Output

```markdown
# Test data plan: <feature or suite>
## Needs
| Test or group | Entities and states | Volume | Strategy | Lifetime | Cleanup |
|---|---|---|---|---|---|
## Factories and builders
| Entity | Factory | Required overrides | Unique fields |
|---|---|---|---|
## Boundary and invalid catalogue
| Field | Constraint | Values |
|---|---|---|
## Volume and distribution (performance only)
## PII handling
| Source field | Class | Technique | Verified by |
|---|---|---|---|
## Reset and cleanup procedure
```

Factory skeleton (Python):

```python
from faker import Faker
fake = Faker(); Faker.seed(1234)

def make_user(**over):
    base = {"id": str(uuid4()), "email": f"u{next(counter)}@example.test",
            "name": fake.name(), "created_at": clock.now()}
    return {**base, **over}
```

## Quality checks

- [ ] No test depends on data created by another test.
- [ ] Generators are seeded and the seed is reported on failure.
- [ ] Every constrained field has boundary and invalid values listed.
- [ ] No raw production PII appears in any non-prod store, and the check method is stated.
- [ ] Cleanup is defined for pass, fail and aborted runs.
- [ ] Volume and skew are justified for performance data.

## Pitfalls

- Using `@example.test` or reserved domains is safe; using real-looking domains can send real email. Block outbound mail in test environments.
- Masking only names while leaving a unique free-text field that identifies the person.
- Sequential ids in tests that hide missing-ownership bugs; use a second tenant or user in the data to test isolation.

## References

- [references/masking-and-generation.md](references/masking-and-generation.md): open when choosing masking functions, writing deterministic tokenisation, or generating bulk data with SQL or Faker.
