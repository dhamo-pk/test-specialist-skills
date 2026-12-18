---
name: soc2-readiness
description: "Prepare for a SOC 2 examination: scope the system, choose Trust Services Criteria and Type 1 or Type 2, build a control matrix, plan evidence and sampling, and run a readiness assessment against common exceptions. Use when a customer asks for a SOC 2 report or before engaging an auditor."
---

# SOC 2 readiness

Take a service organisation from "customers ask for SOC 2" to an evidence-backed control matrix and gap list. SOC 2 is an attestation by an independent CPA firm, not a certificate you self-declare, and the auditor decides the opinion. This skill supports engineering and QA preparation, not legal or audit advice. Status checked 2026-12-18: criteria are the AICPA 2017 Trust Services Criteria with 2022 revised points of focus; an updated version was reported as an exposure draft (secondary source), so confirm the version your auditor will use.

## When to use

- A prospect needs a SOC 2 report; you are choosing scope, dates and an auditor; you want a pre-audit gap check.
- Not for: ISO certification (use `iso27001-readiness`); picking frameworks (use `compliance-scoping`); technical security tests (use `security-testing`, `auth-testing`).

## Inputs to gather

- The service in scope (production system, infrastructure, people, data, vendors), customer commitments and SLAs, existing policies, ticketing, HR and cloud inventories.
- Target report date and customer deadline. Missing: write `Assumption:` and continue.

## Workflow

1. Write the system description: services, infrastructure, software, people, data, procedures, boundaries, subservice organisations (carve-out or inclusive).
2. Choose criteria. Security (Common Criteria CC1-CC9) is required. Add Availability (A), Confidentiality (C), Processing Integrity (PI) or Privacy (P) only when customer commitments need them; each adds controls and cost.
3. Choose type. Type I tests design at a point in time. Type II tests operation over an observation period; default plan: Type I or readiness first only if a customer needs something fast, then Type II with a 3-month first window, then 6 to 12 months. Confirm with the auditor.
4. Build the control matrix: control, criteria mapped, owner, frequency, system, evidence. Reuse policies and tooling you already have.
5. Define evidence per control with sampling rules. Typical auditor samples: populations over 250 items give roughly 25 to 60 samples; small populations get fewer. Treat these as planning figures and ask the auditor. Keep an evidence log with date, system and who collected it.
6. Run the readiness assessment: for each control test design and operation yourself on a sample.
7. Check the common exceptions list in [references/soc2-controls-and-exceptions.md](references/soc2-controls-and-exceptions.md): access reviews missed, offboarding late, changes without approval, vendor reviews missing, restore tests not done, training incomplete.
8. Set up continuous collection (generic): scheduled exports from identity provider, cloud config, ticket and code hosting systems; alert on control drift. Tools are interchangeable; pick on integration fit.
9. Fix gaps, then freeze the start of the observation window with the auditor.

## Output

```markdown
## Scope
System / boundaries / subservice orgs / criteria / Type / window
## Control matrix
| Control id | Description | Criteria | Owner | Frequency | Evidence | Sample rule |
|---|---|---|---|---|---|---|
## Gap table
| Control or criterion | Current state | Evidence | Gap | Severity | Owner | Fix | Due |
|---|---|---|---|---|---|---|---|
## Evidence calendar
| Month | Recurring evidence due | Owner |
|---|---|---|
## Risks to the window
```

Severity default: High = control not operating or no owner (would be an exception); Medium = operates but evidence missing; Low = documentation wording.

## Quality checks

- [ ] Scope names boundaries and subservice organisations.
- [ ] Every selected criterion maps to at least one control.
- [ ] Each control has frequency, owner and a defined evidence artefact.
- [ ] Sampling assumptions are labelled as planning figures to confirm with the auditor.
- [ ] Gaps include severity and a dated fix.
- [ ] No claim that a report is guaranteed or that a vendor tool makes you compliant.

## Pitfalls

- Starting the observation window before controls actually run: every missed occurrence becomes an exception.
- Evidence gathered after the fact: record when and by whom it was created.
- Over-scoping: adding Privacy and Processing Integrity without a commitment that needs them.

## References

- [references/soc2-controls-and-exceptions.md](references/soc2-controls-and-exceptions.md): open for criteria summary, test procedures, exceptions and official sources.
- Related: `compliance-scoping`, `iso27001-readiness` (mapping), `security-testing`, `auth-testing`, `resilience-testing`, `release-readiness`.
