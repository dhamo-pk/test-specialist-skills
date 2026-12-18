---
name: api-testing
description: "Design and write functional, negative and edge-case tests for HTTP APIs: status codes, validation, error shape, pagination, idempotency, concurrency and rate limits. Use when testing a REST or JSON endpoint, reviewing API test coverage, or writing pytest/httpx or Playwright API tests."
---

# API testing

Produce a per-endpoint test matrix and runnable tests that check behaviour at the HTTP boundary, not implementation details.

## When to use

- A new or changed endpoint needs tests, or existing API tests need a coverage review.
- Not for: schema or spec drift and consumer compatibility (use `api-contract-testing`); login, roles and tenant isolation (use `auth-testing`); load and latency (use `performance-testing`).

## Inputs to gather

- The spec (OpenAPI), route code or example requests. If none exists, state `Assumption:` for each inferred field and never invent endpoints or fields.
- Base URL and a safe environment (never production without written approval).
- Auth method for a normal user (details belong to `auth-testing`).
- Documented limits: max page size, rate limit, field lengths, idempotency header name.

## Workflow

1. List endpoints with method, path, required fields, side effects. One row each.
2. For each endpoint apply the checklist in [references/endpoint-checklist.md](references/endpoint-checklist.md). Mark each item applicable, not applicable (with reason), or unknown.
3. Write happy-path tests first: assert status, `Content-Type`, body fields that matter, and the side effect (re-read the resource with GET, do not trust the response alone).
4. Add negative tests, one failure cause per test: missing required field, wrong type, boundary +/-1, empty string, null, unknown field, oversized body. Expect 400 or 422 (pick the API's documented one) and assert the error body shape is the same everywhere.
5. Add state tests: duplicate create (409 or idempotent replay), update of a deleted resource (404 or 410), repeated DELETE.
6. Add concurrency tests where a resource is updated: two writers with the same ETag or version must give one success and one 409 or 412 (never a silent lost update).
7. Add paging, filter and sort tests: first page, last page, past the end (empty list, not error), page size 0, max, max+1, stable order with ties, no duplicates across pages.
8. If rate limits exist, send N+1 requests and assert 429 with `Retry-After`, then assert recovery after the window.
9. Make each test independent: create its own data through the API, use unique names (uuid suffix), clean up in a fixture.
10. Run the suite three times in a row. Any test that changes result is a bug in the test or a real race: investigate before reporting.

## Output

Deliver a table, then the tests.

| Endpoint | Case | Request | Expected status | Expected body or side effect | Test id |
|---|---|---|---|---|---|

Test skeleton (pytest + httpx):

```python
import uuid, httpx, pytest

@pytest.fixture
def client():
    with httpx.Client(base_url="https://api.test.example", timeout=10) as c:
        yield c

def test_create_rejects_missing_name(client):
    r = client.post("/widgets", json={"price": 5})
    assert r.status_code == 422
    assert {"code", "message"} <= r.json().keys()   # shared error shape

def test_stale_etag_gets_412(client):
    w = client.post("/widgets", json={"name": f"w-{uuid.uuid4()}", "price": 5}).json()
    etag = client.get(f"/widgets/{w['id']}").headers["ETag"]
    assert client.put(f"/widgets/{w['id']}", json={"price": 6}, headers={"If-Match": etag}).status_code == 200
    assert client.put(f"/widgets/{w['id']}", json={"price": 7}, headers={"If-Match": etag}).status_code == 412
```

Playwright variant is in [references/playwright-and-supertest.md](references/playwright-and-supertest.md).

## Quality checks

- [ ] Every test asserts status and at least one body or side-effect field, not status alone.
- [ ] Each negative test has exactly one invalid input.
- [ ] Error bodies are asserted against one shared shape.
- [ ] No test depends on another test's data or order.
- [ ] No fixed sleeps; rate-limit tests read `Retry-After`.
- [ ] Unknowns are marked `Assumption:` in the matrix.

## Pitfalls

- Asserting only 200: a handler can return 200 with an error body. Assert the body.
- Testing 404 with an id that is malformed instead of well-formed but absent. Do both and expect 400 and 404 respectively.
- Sharing one global user so parallel tests collide. Create data per test.

## References

- [references/endpoint-checklist.md](references/endpoint-checklist.md): open when building the matrix for an endpoint.
- [references/playwright-and-supertest.md](references/playwright-and-supertest.md): open when the project uses Node, not Python.
