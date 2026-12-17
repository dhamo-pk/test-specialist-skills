# Masking and generation

## Masking choices by field type

| Field | Technique | Keeps | Notes |
|---|---|---|---|
| Email | Replace local part with hash, domain `example.test` | uniqueness, format | `u_<8 hex>@example.test` |
| Name | Substitute from a synthetic list, keyed by hash | plausible look | Do not keep initials |
| Phone | Random digits in a reserved or fictional range | length, country code | |
| Date of birth | Shift by a per-person random offset of +/- 30 days | age band | Do not null it if age logic is tested |
| Address | Replace street and number, keep country and city | locale rules | Postcode formats still validate |
| National id, card number | Generate valid-format fake (Luhn for cards, test BINs) | validation passes | Never keep last four of a real one |
| Free text | Replace with generated text or drop | length | Free text often holds PII |
| Amounts | Keep, or multiply by a per-account constant | distribution | Keep if analytics depend on it |

## Deterministic tokenisation (same input, same output, key held outside the test environment)

```python
import hmac, hashlib

def token(value: str, secret: bytes, prefix="u") -> str:
    digest = hmac.new(secret, value.lower().encode(), hashlib.sha256).hexdigest()[:10]
    return f"{prefix}_{digest}"

masked_email = f"{token(email, SECRET)}@example.test"
```

Same `email` maps to the same token in every table, so joins still work. Rotating `SECRET` changes all tokens.

## Bulk generation in SQL (Postgres)

```sql
INSERT INTO orders (id, customer_id, created_at, total_cents, status)
SELECT g,
       (floor(power(random(), 3) * 100000) + 1)::int,           -- skew: few customers own many orders
       now() - (random() * interval '730 days'),
       (random() * 50000)::int,
       (ARRAY['new','paid','shipped','cancelled'])[1 + floor(random()*4)::int]
FROM generate_series(1, 5000000) g;
```

Call `SELECT setseed(0.42);` first so the data is reproducible.

## Faker with seed and locale (Python)

```python
from faker import Faker
fake = Faker(["en_GB", "de_DE", "ja_JP"])
Faker.seed(1234)
rows = [{"name": fake.name(), "email": fake.unique.email(), "dob": fake.date_of_birth(minimum_age=18, maximum_age=90)}
        for _ in range(1000)]
```

## Property-style generation in JavaScript

```js
import { faker } from '@faker-js/faker';
faker.seed(1234);
const user = () => ({ id: faker.string.uuid(), email: faker.internet.email({ provider: 'example.test' }) });
```

## Boundary catalogue starter

| Type | Values |
|---|---|
| String(50) | "", " ", 1 char, 50 chars, 51 chars, "O'Brien", "<script>x</script>", "a\nb", "e\u0301" vs "\u00e9", "😀" |
| Int | 0, -1, 1, max, max+1 |
| Decimal(10,2) | 0.00, 0.01, 99999999.99, 100000000.00, 0.005 |
| Date | 1970-01-01, 2024-02-29, 2038-01-19, DST start and end instants |
| Email | a@b.co, max length 254, plus-tag, quoted local part, trailing dot |

## Cleanup sweeper sketch

```sql
DELETE FROM orders WHERE test_run_id IS NOT NULL AND created_at < now() - interval '24 hours';
```

Delete child tables first or use cascading deletes defined only in the test schema.
