# SOC 2 controls and exceptions

## Criteria families (Trust Services Criteria 2017, points of focus 2022)

| Family | Topic |
|---|---|
| CC1 | Control environment, ethics, board oversight |
| CC2 | Communication and information |
| CC3 | Risk assessment |
| CC4 | Monitoring |
| CC5 | Control activities |
| CC6 | Logical and physical access |
| CC7 | System operations, detection, incident response |
| CC8 | Change management |
| CC9 | Risk mitigation, vendors |
| A1 | Availability: capacity, backup, recovery |
| C1 | Confidentiality: identify, protect, dispose |
| PI1 | Processing integrity |
| P1-P8 | Privacy |

## Common exceptions and the check that finds them

| Exception | Check |
|---|---|
| Access review not performed or incomplete | Compare review sign-off to full user list from identity provider, per quarter |
| Terminated user kept access | Join HR termination dates to account disable timestamps; target same day |
| Change deployed without approval | Sample merged changes: reviewer present and not the author, ticket linked |
| Vendor not reviewed | Vendor register: review date within 12 months, report or assessment on file |
| Restore never tested | Evidence of a restore test within the period |
| Security training incomplete | Completion above the policy threshold per hire date |
| Vulnerabilities past SLA | Scan export against the patch SLA by severity |
| Incident response not exercised | Tabletop or real incident ticket with timeline |

## Type I vs Type II

Type I: design suitability at a date. Type II: design and operating effectiveness over a window, typically 3 to 12 months. Most buyers ask for Type II.

## Mapping to ISO 27001

Many controls overlap; see `iso27001-readiness` for the Annex A mapping table.

## Sources

- https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- https://www.aicpa-cima.com/resources/download/get-description-criteria-for-your-organizations-soc-2-r-report
