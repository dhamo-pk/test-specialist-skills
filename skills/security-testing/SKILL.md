---
name: security-testing
description: "Plan defensive security testing: lightweight STRIDE threat modeling, OWASP Top 10 test ideas, secrets review and placement of SCA, SAST and DAST tools. Use when threat modeling a feature, adding security checks to CI, or reviewing an application you own or are authorized in writing to test."
---

# Security testing

Turn a feature into a short threat model, a prioritised test list and a CI placement for automated scanners. Defensive purpose only.

## When to use

- A new data flow, integration or file upload is added; a release needs a security pass; CI needs scanners.
- Not for: login, role and tenant checks in depth (use `auth-testing`); deciding overall test priorities (use `risk-based-testing`).

## Inputs to gather

- System under test, its owner, and the environment (non-production preferred).
- Written authorization and scope (hosts, time window, forbidden actions) before ANY active test against a system the user does not own. If it is absent, produce the threat model and static review only, and say active testing is blocked until authorization exists.
- Architecture: data flows, trust boundaries, data classes (personal data, payment, secrets).
- Missing detail: write `Assumption:` and continue; never invent endpoints or hosts.

## Workflow

1. Confirm authorization and scope in writing. Record who approved, the scope and the window. Without approval for third-party systems, proceed only to step 7 (static analysis).
2. Draw the data flows as a list: source, destination, data, protocol, trust boundary crossed.
3. For each flow apply STRIDE (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege). Write a threat only when it is plausible for that flow; skip the rest with "n/a".
4. Rate each threat: likelihood 1-3 times impact 1-3. Default: test score 6 and above now, 3-4 next, below 3 log only.
5. Map threats to tests with [references/owasp-test-ideas.md](references/owasp-test-ideas.md). Each test names the input, the expected safe behaviour and the tool.
6. Review secrets exposure: run `gitleaks detect --source . --log-opts="--all"`, check CI logs, client bundles, error messages and `.env` handling. Any live secret found: report by name and location only, never paste the value, and recommend rotation.
7. Place automated tools using the table below. Static and dependency checks need no authorization on your own code.
8. Run only in-scope active tests, at low rate, on the approved environment. Stop and report at once if real user data or an out-of-scope system appears.
9. Write findings with reproduction steps and a fix, ordered by score.

| Tool class | Example | Runs | Blocking |
|---|---|---|---|
| Secrets | gitleaks | pre-commit and PR | yes |
| SCA | osv-scanner, npm audit | PR and nightly | high or critical only |
| SAST | semgrep --config auto | PR | new findings only |
| DAST baseline | ZAP baseline against staging | nightly | no, review |

## Output

```markdown
## Scope and authorization
Owner / approver / hosts / window / exclusions
## Threat model
| Flow | STRIDE | Threat | L | I | Score | Test id |
|---|---|---|---|---|---|---|
## Test plan
| Test id | Input or action | Expected safe result | Tool | Env |
|---|---|---|---|---|
## Findings
| Id | Score | Location | Evidence | Fix |
|---|---|---|---|---|
## CI placement
| Tool class | Example | Runs | Blocking |
|---|---|---|---|
```

ZAP baseline example: `docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://staging.example.test -m 5`

## Quality checks

- [ ] Authorization and scope are recorded before any active test.
- [ ] Every threat has a score and a test id or an explicit "log only".
- [ ] No secret value appears in the report.
- [ ] Each finding has evidence and a fix, not just a category name.
- [ ] CI table states blocking or not for each tool.
- [ ] Nothing was tested outside the stated scope.

## Pitfalls

- Treating a clean scanner run as proof of safety: scanners miss logic and access flaws. Pair with `auth-testing`.
- Running DAST against production with write endpoints open: use staging with seeded data.
- Failing the build on every low severity SCA hit: teams then mute the check. Gate on high and critical, review the rest weekly.

## References

- [references/owasp-test-ideas.md](references/owasp-test-ideas.md): open when turning threats into concrete test cases.
