# AI Act requirements, tests and dates

## High-risk requirement to test

| Requirement | Article | Testable check | Evidence |
|---|---|---|---|
| Risk management | 9 | Risk file updated each release; residual risks tested | Risk register with test links |
| Data governance | 10 | Dataset provenance, bias checks per group, gaps documented | Data sheet, bias report |
| Technical documentation | 11, Annex IV | Document exists, matches the shipped version | Versioned doc set |
| Record-keeping and logging | 12 | Events logged automatically, retention set, tamper checks | Log sample, config |
| Transparency to deployers | 13 | Instructions state purpose, limits, accuracy, oversight | Instructions for use |
| Human oversight | 14 | Reviewer can understand, override, stop; test override path | Oversight test log |
| Accuracy, robustness, cybersecurity | 15 | Metric thresholds, perturbation tests, adversarial and security tests | Eval reports (see `llm-evaluation-design`, `security-testing`) |
| Quality management system | 17 | Procedures for design, testing, change, incidents | QMS documents |
| Conformity assessment | 43 | Internal control or notified body, per Annex | Declaration of conformity, CE mark |
| Registration | 49 | Entry in EU database where required | Registration record |
| Post-market monitoring | 72 | Monitoring plan and metrics live | Dashboards, reports |
| Serious incident reporting | 73 | Runbook with deadlines; drill run | Drill report |

Deployer duties for high-risk systems (Art. 26) include using per instructions, assigning trained human oversight, monitoring, keeping logs, informing affected workers, and a fundamental rights impact assessment in some cases (Art. 27).

## Dates (status checked 2026-12-18; verify at the sources)

| Item | Date |
|---|---|
| AI Act in force | 1 Aug 2024 |
| Prohibitions, AI literacy | 2 Feb 2025 (literacy duty softened to support measures by the omnibus) |
| GPAI obligations and governance | 2 Aug 2025 |
| Commission fining powers over GPAI providers | 2 Aug 2026 |
| General application, Art. 50 transparency | 2 Aug 2026 |
| Art. 50(2) marking for generative systems on market before 2 Aug 2026 | 2 Dec 2026 |
| New prohibition: non-consensual intimate content and child abuse material | 2 Dec 2026 |
| Annex III high-risk | 2 Dec 2027 |
| National sandboxes | 2 Aug 2027 |
| Annex I high-risk | 2 Aug 2028 |

Pending or uncertain: details of how Art. 50(2) marking is verified (codes of practice, guidelines) were still evolving; one source reported a discrepancy in a limitation period between language versions of Regulation 2026/1744. Read the English Official Journal text.

## Sources

- https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng
- https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- https://oeil.europarl.europa.eu/ (procedure for the AI omnibus)
- https://www.europarl.europa.eu/pdfs/news/expert/2026/6/press_release/20260611IPR45207/20260611IPR45207_en.pdf
