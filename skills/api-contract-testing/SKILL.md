---
name: api-contract-testing
description: Verify that an API implementation, its OpenAPI spec and its consumers agree, and classify changes as breaking or not. Use when adding schemathesis or Pact, reviewing an API change for compatibility, detecting spec drift with oasdiff, or deciding where contract checks run in CI.
---

# API contract testing

Prove that provider, spec and consumers stay compatible, and block breaking changes before release.

## When to use

- A spec exists or is being written, two or more consumers depend on the API, or a change touches request or response shapes.
- Not for: behaviour of individual endpoints (use `api-testing`); authorization rules (use `auth-testing`).

## Inputs to gather

- OpenAPI file path or URL, and the previous released version of it (git tag or published copy).
- List of consumers (web app, mobile, partner) and whether you can edit their tests.
- A non-production base URL for the provider.
- If no spec exists, state `Assumption:` that one will be generated from code, and flag it as unreviewed. Never invent endpoints.

## Workflow

1. Lint the spec first: `npx @stoplight/spectral-cli lint openapi.yaml`. Fix errors before any other step; a wrong spec makes later results meaningless.
2. Detect breaking changes between released and proposed spec: `oasdiff breaking base.yaml new.yaml --fail-on ERR`. Apply the rules in [references/breaking-change-rules.md](references/breaking-change-rules.md). Anything the tool cannot judge goes in the review table.
3. Test the provider against the spec with schemathesis: `schemathesis run openapi.yaml --url $BASE_URL --checks all --max-examples 50`. Default 50 examples per operation; raise to 200 on nightly runs.
4. Triage each failure into one of: implementation bug, spec bug, test-data problem. Never relax a check without recording which of the three it was.
5. For each consumer, write consumer-driven contract tests with Pact: the consumer states only the fields and statuses it actually reads (loose matchers such as `like`, `eachLike`, `regex`), not the whole payload.
6. Publish pacts to a broker (or a shared folder) and have the provider verify them on every provider build. Use `can-i-deploy` before deploying either side.
7. Detect drift on a schedule: run schemathesis against the deployed environment and diff `GET /openapi.json` (if served) against the committed spec with `oasdiff diff`.
8. Place checks in CI: lint and oasdiff on every pull request (seconds); Pact verification on every provider build; schemathesis at 50 examples per PR if under 3 minutes, else nightly.

## Output

```markdown
## Contract review: <api name> <old version> -> <new version>
### Verdict: SAFE | BREAKING | NEEDS DECISION
### Changes
| Operation | Change | Class (breaking / non-breaking / unknown) | Consumers affected | Action |
|---|---|---|---|---|
### Provider vs spec failures
| Operation | Check failed | Triage (impl / spec / data) | Fix |
|---|---|---|---|
### CI placement
| Check | Trigger | Budget | Blocking? |
|---|---|---|---|
```

Pact consumer skeleton (JS):

```ts
provider.addInteraction()
  .given('widget 1 exists')
  .uponReceiving('get widget')
  .withRequest('GET', '/widgets/1')
  .willRespondWith(200, b => b.jsonBody({ id: like(1), name: like('x') }));
```

## Quality checks

- [ ] Spec linted with zero errors before diffing.
- [ ] Every change has a breaking class and a named consumer impact or "none known".
- [ ] Pact bodies include only fields the consumer uses.
- [ ] Each schemathesis failure has a triage label.
- [ ] CI table states which checks block merge.
- [ ] No endpoint or field appears that is not in the supplied spec.

## Pitfalls

- Treating "added required request field" as non-breaking: it breaks every existing client.
- Pact bodies copied from full responses: provider can then never add or reorder anything. Match types, not values.
- Fuzzing a shared environment with write operations: use `--exclude-method DELETE` or a disposable environment.

## References

- [references/breaking-change-rules.md](references/breaking-change-rules.md): open when classifying a diff or answering "is this breaking?".
