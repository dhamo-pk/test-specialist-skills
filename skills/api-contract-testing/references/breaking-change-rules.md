# Breaking vs non-breaking rules

Perspective: an existing client written against the old spec must keep working.

## Breaking (block or version-bump)
- Remove or rename an endpoint, method, path parameter or response field.
- Add a required request field, query parameter or header.
- Make an optional request field required; narrow a type; shrink an enum accepted in requests; lower a max length; raise a min.
- Change a field type or format (integer to string, date to date-time).
- Add a value to a response enum when clients switch exhaustively (treat as breaking unless the spec says enums are open).
- Remove a response status clients handle; change success status (200 to 201) when clients check it.
- Change error body shape or error codes clients match on.
- Tighten auth (new required scope) or remove an auth method.
- Change default sort, page size or pagination style.

## Non-breaking
- Add an endpoint, optional request field, optional query parameter.
- Add a response field (clients must ignore unknown fields: confirm for strict-schema consumers).
- Widen request validation (longer max length, extra enum value accepted).
- Add a new response header or a new documented error for a new failure mode.

## Unknown, needs a human
- Semantics change with the same schema (rounding, timezone, units, default value).
- Performance or rate-limit change.
- Deprecation: allowed, but needs `deprecated: true`, a `Sunset` header and a date.

## Tool commands
- `oasdiff breaking old.yaml new.yaml --fail-on ERR` for CI gating.
- `oasdiff changelog old.yaml new.yaml` for the review table.
- `pact-broker can-i-deploy --pacticipant web --version $SHA --to-environment prod`.
