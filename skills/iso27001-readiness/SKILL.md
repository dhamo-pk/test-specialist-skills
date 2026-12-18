---
name: iso27001-readiness
description: "Prepare an organisation for ISO/IEC 27001:2022 certification: clauses 4-10, the 93 Annex A controls, risk assessment and treatment, Statement of Applicability, internal audit, management review, corrective action and Stage 1 and Stage 2 audits. Use when starting an ISMS, running a gap analysis, or mapping ISO 27001 to SOC 2."
---

# ISO 27001 readiness

Build and test an information security management system (ISMS) so a certification body can pass it. Certification is awarded by an accredited body, not by you. This is preparation support, not audit or legal advice. Status checked 2026-12-18: ISO/IEC 27001:2022 with Amd 1:2024 (climate change added to clauses 4.1 and 4.2) is current per secondary sources; the 2013 edition transition ended 31 Oct 2025. Confirm at the ISO catalogue.

## When to use

- A customer or tender requires an ISO 27001 certificate; an ISMS is being built; a pre-audit gap check is due.
- Not for: SOC 2 attestation (use `soc2-readiness`); framework selection (use `compliance-scoping`); NIS2 or DORA duties (use `eu-cybersecurity-compliance`).

## Inputs to gather

- Scope candidates (sites, services, teams), existing policies, risk register, asset list, supplier list, past audit reports, target audit dates.
- Missing: state `Assumption:` and continue; never invent policies that do not exist.

## Workflow

1. Define context and scope (clause 4): interested parties, requirements, climate relevance decision (Amd 1), scope statement with boundaries and interfaces.
2. Leadership (clause 5): policy signed by top management, roles and authorities assigned.
3. Risk method (6.1.2): fix criteria, scales and acceptance level before scoring. Default: likelihood 1-5 times impact 1-5; accept below 8, treat 8 and above. Judgment call; document it.
4. Risk assessment and treatment plan (6.1.2, 6.1.3): list assets, threats, risks, owners, treatment (modify, retain, avoid, share).
5. Statement of Applicability: all 93 Annex A controls (4 themes: Organizational 37, People 8, Physical 14, Technological 34) each with applicable yes or no, justification, implementation status. Exclusions need a reason tied to the risk assessment, not cost.
6. Objectives and support (6, 7): measurable security objectives, competence, awareness, documented information control.
7. Operation (8): run the treatment plan, change planning, supplier control.
8. Performance evaluation (9): monitoring metrics, internal audit programme (every clause and control at least once per cycle, independent auditor), management review with required inputs.
9. Improvement (10): nonconformity log with root cause, correction, corrective action and effectiveness check.
10. Certification: Stage 1 is a documentation and readiness review; Stage 2 tests implementation and operation; surveillance audits normally yearly in the 3-year cycle; recertification in year 3. Allow at least one full internal audit and management review before Stage 2.
11. Map to SOC 2 with [references/iso27001-mapping.md](references/iso27001-mapping.md) to reuse evidence.

## Output

```markdown
## Scope statement
## Clause readiness
| Clause | Requirement | Evidence | Status | Gap | Severity | Owner | Fix |
|---|---|---|---|---|---|---|---|
## Statement of Applicability
| Control | Applicable | Justification | Status | Evidence |
|---|---|---|---|---|
## Risk register extract
| Risk | Asset | L | I | Score | Treatment | Owner | Residual |
|---|---|---|---|---|---|---|---|
## Audit calendar
| Activity | Date | Owner |
|---|---|---|
## Nonconformity log
| Id | Finding | Root cause | Correction | Corrective action | Verified |
|---|---|---|---|---|---|
```

Severity default: High = missing mandatory clause evidence or untested control claimed implemented; Medium = partial; Low = wording.

## Quality checks

- [ ] SoA lists all 93 controls with a justification each.
- [ ] Risk criteria were fixed before scores were assigned.
- [ ] Internal audit was independent and covers all clauses.
- [ ] Management review minutes show required inputs and decisions.
- [ ] Each nonconformity has root cause and an effectiveness check.
- [ ] Status and dates carry "checked 2026-12-18" with official source to re-verify.

## Pitfalls

- Writing policies nobody follows: auditors sample practice, not just documents.
- Marking controls "implemented" without evidence; mark partial instead.
- Scope too wide for the first audit: start with the service customers ask about.

## References

- [references/iso27001-mapping.md](references/iso27001-mapping.md): open for the Annex A themes, clause checklist, SOC 2 mapping and sources.
- Related: `compliance-scoping`, `soc2-readiness`, `security-testing`, `release-readiness`.
