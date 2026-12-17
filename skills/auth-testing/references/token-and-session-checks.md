# Token and session checks

## JWT
- Expired token (`exp` in the past) is rejected; token with `nbf` in the future is rejected.
- `alg: none` with empty signature is rejected.
- HS256 token signed with the RS256 public key as the secret is rejected (algorithm confusion). The server must pin the expected algorithm.
- Modified payload with the old signature is rejected.
- `kid` header with path traversal, SQL text or a URL does not change which key is used.
- `iss` and `aud` are validated; a token minted for service X is rejected by service Y.
- Role or tenant claims are never taken from a client-editable place.
- Token not in URLs or logs.

## Refresh and revocation
- Refresh token rotates on use; reusing the old one fails and (ideally) revokes the family.
- Logout invalidates refresh token and, for stateful sessions, the access session.
- Password change and role change invalidate existing sessions or tokens within the documented time.
- Disabled user cannot use an unexpired token. Measure how long it still works and record it.

## Cookies and sessions
- Session id changes at login (fixation).
- Flags: `HttpOnly`, `Secure`, `SameSite=Lax` or `Strict`, narrow `Path` and `Domain`.
- Idle timeout and absolute timeout both enforced server side.
- State-changing requests need a CSRF defence (token or SameSite plus origin check).
- Concurrent sessions follow policy (limit or list and revoke).

## Login, lockout, reset
- Same message and similar response time for unknown user and wrong password.
- Lockout after the configured attempts; counter is per account, not only per IP; unlock path works.
- Reset token: random, single use, expires (default check: 1 hour or less), invalidated by a newer request, not leaked in the Referer header or a response body.
- Reset response is identical whether or not the email exists.
- MFA: code single use, short window, attempt limited; calling the post-MFA endpoint without completing MFA fails; recovery codes are single use.
