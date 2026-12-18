---
name: compliance-scoping
description: Decide which compliance frameworks apply to a product or organisation (GDPR and ePrivacy, NIS2, DORA, CRA, EU AI Act, European Accessibility Act, SOC 2, ISO 27001) and produce an applicability matrix and a prioritised roadmap with shared evidence. Use when starting a compliance programme, entering the EU market, or answering a customer questionnaire.
---

# Compliance scoping

Turn the key facts about the business into a reasoned applicability matrix and an ordered roadmap. This is engineering and QA support, not legal advice: every conclusion needs confirmation by a qualified person (lawyer, DPO or auditor). Status checked 2026-12-18; re-verify dates in [references/framework-facts.md](references/framework-facts.md) against the official source before advising.

## When to use

- A team asks "which regulations or certifications do we need?" or a deal is blocked by a security or privacy questionnaire.
- A product is launched in a new market, adds AI features, ships hardware or software to consumers, or starts processing a new data class.
- Not for: reviewing one framework in depth (use `gdpr-compliance-review`, `soc2-readiness`, `iso27001-readiness`, `eu-ai-act-compliance`, `eu-cybersecurity-compliance` or `european-accessibility-act`); ranking test effort (use `risk-based-testing`).

## Inputs to gather

Ask these seven questions; for any unanswered one write `Assumption:` and continue. Never invent facts about the company.
1. Data: personal data of people in the EU or EEA? Special categories, children, payments, health? Volume?
2. Sector: finance, energy, transport, health, digital infrastructure, ICT services to those sectors?
3. Size: headcount, turnover, balance sheet (microenterprise below 10 staff and EUR 2m; small below 50 and EUR 10m; medium below 250).
4. Customers: consumers (B2C), businesses, public sector, enterprise buyers who ask for SOC 2 or ISO 27001.
5. Product type: SaaS, mobile app, hardware or software with a network connection, AI system, e-commerce, banking or telecom service.
6. Markets: which EU member states, UK, US, others. National laws exist on top of EU law (for example NIS2 transposition laws), so list countries.
7. Role: for AI, are we provider, deployer, importer or distributor? For data, controller or processor?

## Workflow

1. Fill the question answers. Mark each as Known, Assumed or Unknown.
2. Apply the triggers in the table below to each framework. A framework is Applies, Likely, Unlikely or Unknown, with a one-line reason tied to an answer.
3. Rate each Applies or Likely item for urgency: legal deadline passed or within 12 months = High; customer-driven certification = Medium; voluntary = Low.
4. Map shared controls (access control, logging, incident response, vendor management, change management, risk assessment, secure development) so one piece of evidence is reused. See [references/control-overlap.md](references/control-overlap.md).
5. Order the roadmap: legal obligations first, then the certification that unblocks most revenue, then the rest. Group by shared control so work is done once.
6. List open questions that change the result and who can answer them (legal, DPO, product owner).

| Framework | Trigger (apply when) |
|---|---|
| GDPR and ePrivacy | Personal data of people in the EU, or offering services to them, or cookies and similar tracking |
| NIS2 | Medium or large entity in a covered sector, or a supplier named by a covered customer; check national law |
| DORA | Financial entity in scope, or an ICT third-party provider to one |
| CRA | Product with digital elements (hardware or software with a data connection) placed on the EU market |
| EU AI Act | Develops, deploys, imports or distributes an AI system in the EU, or output is used in the EU |
| EAA | Consumer products and services listed in the Directive, unless a microenterprise services exemption applies |
| SOC 2 | Customers (often US) ask for an independent report on a service you operate |
| ISO 27001 | Customers or tenders ask for an ISMS certificate; also a base for NIS2 and DORA work |

## Output

```markdown
## Facts and assumptions
| # | Question | Answer | Known / Assumed / Unknown |
|---|---|---|---|
## Applicability matrix
| Framework | Verdict | Reason (tied to answer #) | Deadline or driver | Confidence | Confirm with |
|---|---|---|---|---|---|
## Shared evidence map
| Control area | Frameworks served | Evidence artefact | Owner |
|---|---|---|---|
## Roadmap
| Order | Workstream | Frameworks covered | Effort S/M/L | Target date | Dependency |
|---|---|---|---|---|---|
## Open questions
```

End with "Not legal advice; confirm with a qualified person."

## Quality checks

- [ ] Every verdict cites an answer number, not a feeling.
- [ ] Unknown inputs are labelled `Assumption:` and listed under open questions.
- [ ] Dates carry "Status checked <date>" and point to the official source.
- [ ] Shared controls appear once in the evidence map.
- [ ] National-law caveat is stated for NIS2, EAA and any sector rule.
- [ ] No legal conclusion is stated as final.

## Pitfalls

- Treating a certificate as a legal duty: SOC 2 and ISO 27001 are voluntary; GDPR, NIS2, DORA, CRA, AI Act and EAA are law.
- Scoping on company headquarters: applicability follows where users are and where products are placed.
- Treating a vendor's certificate as covering your own product: scope what you operate.

## References

- [references/framework-facts.md](references/framework-facts.md): open for dates, status, and official source URLs per framework.
- [references/control-overlap.md](references/control-overlap.md): open when building the shared-evidence map.
- Deep dives: `gdpr-compliance-review`, `soc2-readiness`, `iso27001-readiness`, `eu-ai-act-compliance`, `eu-cybersecurity-compliance`, `european-accessibility-act`. Related testing skills: `security-testing`, `auth-testing`, `accessibility-testing`, `release-readiness`.
