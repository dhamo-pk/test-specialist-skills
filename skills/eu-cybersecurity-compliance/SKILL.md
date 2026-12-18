---
name: eu-cybersecurity-compliance
description: "Find and test the EU cybersecurity obligations that apply: NIS2 (essential or important entity, Art. 21 measures, incident reporting), DORA for financial entities (ICT risk, incident reporting, resilience testing, third-party register) and the Cyber Resilience Act for products with digital elements. Use when a company or product may fall under NIS2, DORA or CRA."
---

# EU cybersecurity compliance

Run an applicability decision first, then build a gap table and tests for the regimes that apply. This is engineering support, not legal advice; confirm scope and conclusions with a qualified person. Status checked 2026-12-18; re-verify dates at the sources in [references/eu-cyber-requirements.md](references/eu-cyber-requirements.md).

## When to use

- A company may be an essential or important entity, a financial entity or ICT provider to one, or it ships hardware or software with a network connection to the EU.
- Not for: general threat modelling (use `security-testing`); access control tests (use `auth-testing`); recovery and failure tests (use `resilience-testing`); choosing among all frameworks (use `compliance-scoping`).

## Inputs to gather

- Sector and size, member states, customers in scope, product list with how it connects, supplier list, existing incident process, SBOM tooling. Missing: `Assumption:` and continue; never invent entity status.

## Workflow

1. Applicability decision (record the answer for each):
   - DORA: financial entity in scope (banks, insurers, payment and e-money, investment firms, crypto-asset providers and others) or ICT third-party provider to one. DORA applies since 17 Jan 2025 and is lex specialis for those entities against NIS2.
   - NIS2: medium or large entity in an Annex I (high criticality) or Annex II (other critical) sector = essential or important; entities listed in Art. 2(2) (e.g. DNS providers, TLD registries, qualified trust services) regardless of size. National transposition laws differ, so name the country law.
   - CRA: product with digital elements placed on the EU market (not covered by sector rules that exclude it).
2. NIS2 checks: Art. 21 risk measures (risk analysis, incident handling, business continuity, supply chain security, secure acquisition and development, vulnerability handling, effectiveness assessment, cyber hygiene and training, cryptography, access control, MFA); management body approval and training (Art. 20). Reporting: early warning within 24 hours of awareness, incident notification within 72 hours, final report within one month. Test by running a timed incident drill.
3. DORA checks: ICT risk management framework approved by management; incident classification with major-incident reporting (initial, intermediate, final reports; verify current RTS times); digital operational resilience testing, with threat-led penetration testing (TLPT) at least every three years for designated entities; register of information on ICT third-party arrangements; exit plans and contract clauses.
4. CRA checks: essential requirements (secure by default, no known exploitable vulnerabilities at release, security updates, access control, data protection, logging); vulnerability handling process and a coordinated disclosure contact; SBOM in a common format; support period of at least five years unless the product is expected to last less; technical documentation, conformity assessment, EU declaration and CE marking. Reporting actively exploited vulnerabilities and severe incidents: early warning 24 hours, notification 72 hours, final report (14 days after a fix for vulnerabilities; one month for incidents), from 11 Sep 2026; main obligations from 11 Dec 2027.
5. Turn each requirement into a test or evidence request using the templates in the reference.
6. Produce the gap table; rank High where a legal duty is already live and unmet.

Quick SBOM check: `syft dir:. -o cyclonedx-json > sbom.json && grype sbom:sbom.json --fail-on high`

## Output

```markdown
## Applicability
| Regime | Applies | Reason | National law checked | Confidence |
|---|---|---|---|---|
## Gap table
| Requirement or article | Current state | Evidence | Gap | Severity | Owner | Fix |
|---|---|---|---|---|---|---|
## Test cases
| Id | Requirement | Test | Expected | Result |
|---|---|---|---|---|
## Reporting clock drill
| Step | Time from awareness | Owner | Done |
|---|---|---|---|
## Dates and status checked
```

## Quality checks

- [ ] Applicability is decided per regime before any gap analysis.
- [ ] Reporting deadlines are tested with a timed drill, not only documented.
- [ ] Every CRA product has an SBOM and a vulnerability contact.
- [ ] Dates carry "Status checked 2026-12-18" and a source URL.
- [ ] National transposition law is named for NIS2.
- [ ] "Not legal advice" is stated.

## Pitfalls

- Assuming NIS2 or DORA applies because a customer is regulated: check direct scope and contractual flow-down separately.
- Treating the 24 hour clock as starting at root-cause confirmation: it starts at awareness.
- Stopping at policy documents: auditors and regulators ask for evidence of operation.

## References

- [references/eu-cyber-requirements.md](references/eu-cyber-requirements.md): open for requirement tables, drill template, dates and sources.
- Related: `compliance-scoping`, `security-testing`, `auth-testing`, `resilience-testing`, `release-readiness`, `test-data-design`.
