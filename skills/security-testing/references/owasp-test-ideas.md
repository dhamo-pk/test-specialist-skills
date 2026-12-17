# OWASP Top 10 test ideas (own or authorized systems only)

| Category | Test ideas |
|---|---|
| Broken access control | Change ids in URLs and bodies; call admin routes as a user; force-browse unlisted paths. Detail in `auth-testing`. |
| Cryptographic failures | HTTP redirects to HTTPS and HSTS present; no TLS below 1.2; passwords stored with argon2, bcrypt or scrypt; sensitive data absent from URLs and logs. |
| Injection | Quote, `'--`, `{{7*7}}`, `$(id)`, `../../etc/passwd`, `<script>` in each input; expect rejection or inert storage and output encoding. Use parameterised-query review in code. |
| Insecure design | Abuse cases: skip a workflow step, replay a coupon, race two checkouts, negative quantity. |
| Security misconfiguration | Debug mode off, default credentials absent, directory listing off, CORS not `*` with credentials, security headers (`Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`), verbose errors off. |
| Vulnerable components | `osv-scanner -r .`, `npm audit --omit=dev`, `pip-audit`; check reachability before ranking. |
| Authentication failures | Covered in `auth-testing`. |
| Integrity failures | Unsigned updates, CI that runs untrusted pull-request code with secrets, deserialising user data. |
| Logging failures | Failed logins, access denials and admin actions are logged with user and time; no secrets or full card numbers in logs; log injection via newlines. |
| SSRF | URL-fetching features: try `http://169.254.169.254/`, `http://localhost`, internal hostnames, redirects to them; expect an allowlist block. |

## File upload
Wrong extension vs content type, double extension, oversized file, SVG with script, path traversal in filename, zip bomb, files served from a separate origin with `Content-Disposition: attachment`.

## Abuse of limits
Request body size, array length, regex-heavy input, pagination size, concurrent exports. Expect 4xx or throttling, not slowdown.
