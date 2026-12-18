---
name: auth-testing
description: "Check authentication, authorization and session handling: login, MFA, lockout, reset, token expiry and revocation, JWT pitfalls, role-by-resource-by-action matrices, IDOR and tenant isolation. Use when reviewing or testing login flows, access control, API tokens or sessions in an application you own or are authorized to test."
---

# Auth testing

Find who-can-do-what failures: wrong identity accepted, wrong permission granted, or session kept alive when it should die.

## When to use

- A feature adds login, roles, tokens, sharing or multi-tenancy, or an access-control bug was reported.
- Not for: general vulnerability scanning and threat modeling (use `security-testing`); generic endpoint behaviour (use `api-testing`).

## Inputs to gather

- Auth mechanism (session cookie, JWT, OAuth, API key), identity provider, token lifetimes.
- Roles and resources list. If missing, derive from the UI or routes and write `Assumption:` per role; never invent roles.
- At least two test users per role and two tenants (A and B), in a non-production environment you own or have written authorization to test.
- Lockout, reset and MFA policy values (attempts, window, expiry).

## Workflow

1. Build the access matrix: rows are resources, columns are roles plus "anonymous", cells are allowed or denied per action (read, create, update, delete, plus special actions like export or invite). Use the template in Output.
2. Test every denied cell through the API directly, not the UI. Expect 401 for no identity, 403 for wrong role, 404 when existence must be hidden. Record which the app returns.
3. Test object-level access (BOLA/IDOR): as user A, request user B's object ids on every endpoint that takes an id. Also try ids in body, query and nested paths. Expect 403 or 404 and no data in the body.
4. Test function-level access: call admin endpoints as a normal user; call write verbs where only read is shown in the UI; change `role` or `tenantId` in a body (mass assignment) and expect it ignored.
5. Test tenant isolation: list, search, export and aggregate endpoints as tenant A must never include tenant B rows. Check caches and file URLs too.
6. Test authentication: wrong password and unknown user give the same message and similar timing; lockout after the configured attempts; reset links are single-use, expire, and do not reveal account existence; MFA cannot be skipped by calling a later step directly.
7. Test tokens using [references/token-and-session-checks.md](references/token-and-session-checks.md): expiry, refresh rotation, revocation on logout and password change, JWT `alg: none`, key confusion, `kid` handling, audience and issuer checks.
8. Test sessions: new session id after login (fixation), logout invalidates the server side session, cookie flags `HttpOnly`, `Secure`, `SameSite`, idle and absolute timeout.
9. Report each failure with the two identities involved, the exact request and the leaked or permitted action.

## Output

```markdown
## Access matrix (R=read C=create U=update D=delete, - denied)
| Resource | anonymous | user | manager | admin | other tenant |
|---|---|---|---|---|---|
## Findings
| Id | Area (authn/authz/session) | Identity used | Request | Expected | Actual | Severity |
|---|---|---|---|---|---|---|
## Not tested and why
```

Cross-user test skeleton:

```python
def test_user_cannot_read_other_users_invoice(client, token_a, invoice_of_b):
    r = client.get(f"/invoices/{invoice_of_b}", headers={"Authorization": f"Bearer {token_a}"})
    assert r.status_code in (403, 404)
    assert "amount" not in r.text
```

## Quality checks

- [ ] Every denied matrix cell has a test or an explicit reason it was skipped.
- [ ] Each id-taking endpoint was tried with another user's id.
- [ ] Tests used API calls, not only UI clicks.
- [ ] 401, 403 and 404 usage is recorded, not assumed.
- [ ] Test accounts and tenants are not production.
- [ ] Findings show both identities and the exact request.

## Pitfalls

- Testing only with the admin user, so denials are never seen.
- Checking the status but not the body: a 403 page that still embeds the data is a leak.
- Reusing a token after the test user's role changed: tokens may carry stale claims. Test both fresh and old tokens.

## References

- [references/token-and-session-checks.md](references/token-and-session-checks.md): open for JWT, refresh, revocation, cookie and lockout checks.
