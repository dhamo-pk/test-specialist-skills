# EU cybersecurity requirements

## Reporting clocks

| Regime | First | Second | Final |
|---|---|---|---|
| NIS2 (Art. 23) | Early warning, 24 h from awareness | Incident notification, 72 h | Final report within 1 month of notification |
| DORA major ICT incident | Initial report shortly after classification (RTS sets hours; verify) | Intermediate report | Final report after root-cause (verify RTS) |
| CRA exploited vulnerability or severe incident | Early warning, 24 h | Notification, 72 h | Vulnerability: 14 days after fix available. Incident: 1 month after notification |
| GDPR (for comparison) | Authority notice, 72 h | n/a | n/a |

Drill: inject a scenario, record awareness time, then time the draft of each report against the table above.

## NIS2 Art. 21 test ideas

| Measure | Test or evidence |
|---|---|
| Risk analysis | Current risk register approved by management |
| Incident handling | Runbook, drill record |
| Business continuity | Backup restore test result |
| Supply chain | Supplier register with security review dates |
| Vulnerability handling | Scan reports, patch SLA metrics |
| Cryptography | TLS config scan, key management policy |
| Access control and MFA | MFA coverage report (see `auth-testing`) |

## DORA pillars

ICT risk management; incident management and reporting; resilience testing (TLPT every three years for designated entities); ICT third-party risk (register of information, contract clauses, oversight of critical providers); information sharing.

## CRA lifecycle

Design (risk assessment, secure by default) -> build (SBOM, dependency checks) -> release (documentation, conformity, CE mark) -> support (updates, vulnerability handling, at least five years) -> reporting (24 h, 72 h, final). Product classes (default, important, critical) change conformity route; check the annex lists.

## Status checked 2026-12-18

- CRA reporting start 11 Sep 2026 confirmed on the Commission page; full application 11 Dec 2027 (primary text).
- NIS2: reports (secondary) say 24 of 27 member states had laws in force in Nov 2026 and four were referred to the Court of Justice on 8 July 2026; verify the country you need.
- DORA RTS and ITS timings and the list of critical ICT third-party providers: verify with the ESAs.

## Sources

- https://eur-lex.europa.eu/eli/dir/2022/2555/oj
- https://eur-lex.europa.eu/eli/reg/2022/2554/oj
- https://eur-lex.europa.eu/eli/reg/2024/2847/oj
- https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- https://digital-strategy.ec.europa.eu/en/policies/nis2-directive
- https://www.enisa.europa.eu/topics/cybersecurity-policy
- https://www.eba.europa.eu/activities/direct-supervision-and-oversight/digital-operational-resilience-act
- https://www.esma.europa.eu/ and https://www.eiopa.europa.eu/
