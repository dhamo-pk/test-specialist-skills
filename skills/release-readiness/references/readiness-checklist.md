# Readiness checklist

| Area | Evidence to request |
|------|---------------------|
| Functional | Critical-path results for this build, not an earlier one |
| Defects | Open list by severity with workaround status |
| Regression | Selected regression run result and flaky exclusions, listed |
| Performance | Load test result vs baseline (p95, error rate, throughput) |
| Security | Scan results, open findings by severity, secrets check |
| Accessibility | Automated scan plus manual check of key flows, for user-facing changes |
| Data | Migration dry run on production-sized data; backup identifier; restore path |
| Compatibility | Supported browsers/devices and API clients (old versions still in use) |
| Config | Environment variables, flags and their production values reviewed |
| Observability | Dashboards, alerts, log search for the new code paths exist |
| Operations | On-call named, runbook updated, support briefed |
| Communication | Release notes, customer notice if behaviour changes |

## Smoke check template

| # | Check | How | Expected | Time |
|---|-------|-----|----------|------|
| 1 | Health endpoint | `curl -fsS https://<host>/health` | 200 and version equals the release | 1 min |
| 2 | Sign in | Real test account | Lands on home | 2 min |
| 3 | Core write | Create and delete one record owned by a test tenant | Success and visible | 3 min |
| 4 | Payment or core integration | Sandbox or zero-value transaction if available | Completes | 3 min |
| 5 | Error rate | Dashboard | Below baseline + 1 point | 5 min |

Use only hosts, accounts and endpoints that exist in your system; add checks for each critical path.
