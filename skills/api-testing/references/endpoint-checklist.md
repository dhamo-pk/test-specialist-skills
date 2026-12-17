# Per-endpoint checklist

Mark each line applicable, not applicable (reason) or unknown.

## Request
- Required fields: each omitted in turn.
- Types: string for number, number for string, array for object, null.
- Boundaries: min, min-1, max, max+1 for numbers and lengths; empty string; whitespace only.
- Unicode: emoji, RTL text, combining characters, 4-byte characters in text fields.
- Unknown fields: ignored or rejected, as documented.
- Body: malformed JSON, wrong `Content-Type`, empty body, body over the size limit (413).
- Path and query: malformed id (400), well-formed absent id (404), duplicated query parameter, unknown parameter.

## Response
- Status per documented case (200, 201 with `Location`, 204 with no body, 400/422, 404, 409, 412, 429).
- `Content-Type` and charset; no stack traces or internal hostnames in errors.
- Error shape identical across endpoints (code, message, field details).
- Dates ISO 8601 with timezone; money not as float; ids stable type.
- Method not allowed returns 405 with `Allow` header; HEAD and OPTIONS behave.

## Behaviour
- Create then GET returns the same data; fields the server sets (id, timestamps) are present.
- Update: partial vs full (PUT vs PATCH) semantics; omitted field kept (PATCH) or reset (PUT).
- Delete: repeat gives 404 or 204 consistently; dependants cascade or block (409).
- Idempotency: same `Idempotency-Key` and same body replays the first response; same key with a different body gives 422 or 409; no duplicate side effect.
- Concurrency: stale ETag or version gives 412 or 409; two parallel creates with a unique constraint give one 201 and one 409.
- Pagination: default size, max size, past-the-end, cursor tampering gives 400, stable sort tie-breaker, no skipped or repeated rows when data changes between pages.
- Filtering and sorting: unknown field gives 400, injection characters are treated as data, empty result is `[]` not error.
- Rate limit: 429 plus `Retry-After`; limit keyed per user or key, not shared globally.
- Versioning: old version still works until its documented sunset; unknown version gives a clear error.
- Timeouts: slow downstream gives 502/503/504, not a hung request.
