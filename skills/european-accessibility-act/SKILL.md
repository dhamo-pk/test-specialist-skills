---
name: european-accessibility-act
description: Check conformity with the European Accessibility Act (Directive 2019/882): which products and services are in scope, microenterprise exemption, EN 301 549 and WCAG as presumption of conformity, accessibility statement, disproportionate burden and evidence to keep. Use when selling consumer products or digital services in the EU.
---

# European Accessibility Act

Decide whether the EAA applies, map requirements to testable criteria, and assemble evidence. This is engineering and QA support, not legal advice; national laws differ and a qualified person must confirm conclusions. Status checked 2026-12-18; re-verify at the sources in [references/eaa-scope-and-evidence.md](references/eaa-scope-and-evidence.md).

## When to use

- An e-commerce, banking, telecom, transport, e-book or consumer-product team sells in the EU; a market surveillance letter or tender asks for accessibility proof.
- Not for: running the actual WCAG test passes (use `accessibility-testing`); selecting frameworks (use `compliance-scoping`); visual polish (use `ui-visual-polish`).

## Inputs to gather

- Product and service list, markets, company size (staff and turnover), existing audits, VPATs or statements, third-party components. Missing: `Assumption:` and continue.

## Workflow

1. Scope. In scope products include consumer general-purpose computers and operating systems, self-service terminals (payment, ticketing, check-in, ATMs), smartphones, e-readers, routers and TV equipment with interactive features. In scope services include electronic communications, audiovisual media services access, passenger transport (websites, apps, ticketing), consumer banking, e-books and dedicated software, and e-commerce. Applies since 28 June 2025.
2. Exemptions: microenterprises providing services (fewer than 10 staff and turnover or balance sheet at or below EUR 2m) are exempt; microenterprises making products are not. Disproportionate burden or fundamental alteration of the product can be claimed with a written assessment, notified to the authority; reassess at least every five years or when the offer changes. Transitional rules exist for existing service contracts and terminals; check the national law.
3. Pick the technical yardstick. Conforming to a harmonised standard gives a presumption of conformity once cited in the Official Journal. EN 301 549 v3.2.1 maps to WCAG 2.1 AA for web content. EN 301 549 v4.1.1 (published Sep 2026) moves to WCAG 2.2 A and AA; at last check its Official Journal citation under the EAA was pending, so test to WCAG 2.2 AA as good practice and report 2.1 AA results separately.
4. Test key journeys (sign-up, search, product pages, cart, checkout, payment, account, support, documents) with `accessibility-testing`: automated scan, keyboard, screen reader, zoom and reflow, contrast, forms and errors, captions and transcripts. Include PDFs, emails and e-tickets that are part of the service.
5. Non-web criteria: for products check packaging and documentation accessibility, support services, and alternative modes of operation.
6. Information obligations: services must state in terms or on the site how they meet requirements (accessibility statement with conformance level, known gaps, feedback contact, enforcement route). Products need instructions and a declaration.
7. Evidence and cadence: keep audit reports, test dates, remediation tickets, statement version and sign-off; retest on release. Link to `release-readiness` as a gate.
8. Enforcement: member state authorities set penalties and complaint routes; record which country.

## Output

```markdown
## Scope decision
| Product or service | In scope | Exemption | Basis | Confirm with |
|---|---|---|---|---|
## Requirement map
| Journey or requirement | Criterion (WCAG 2.1 / 2.2, EN 301 549 clause) | Test | Result | Evidence |
|---|---|---|---|---|
## Gap table
| Requirement | Current state | Evidence | Gap | Severity | Owner | Fix |
|---|---|---|---|---|---|---|
## Evidence pack
| Artefact | Date | Owner |
|---|---|---|
## Statement draft status
```

Severity default: High = a blocker on checkout, sign-in or payment; Medium = non-blocking failure; Low = best practice.

## Quality checks

- [ ] Each product or service has an in-scope verdict with a reason.
- [ ] Microenterprise and disproportionate-burden claims are documented, not assumed.
- [ ] Results are stated per WCAG version, with 2.2 reported separately from 2.1.
- [ ] Core journeys were tested with keyboard and a screen reader, not only a scanner.
- [ ] The statement has a feedback contact and known gaps.
- [ ] "Not legal advice" and the status date are present.

## Pitfalls

- Relying on an overlay or automated score: scanners find a minority of issues.
- Claiming presumption of conformity from a standard not yet cited in the Official Journal.
- Forgetting third-party widgets (payments, chat, booking) that you embed.

## References

- [references/eaa-scope-and-evidence.md](references/eaa-scope-and-evidence.md): open for scope detail, statement template, evidence list and official sources.
- Related: `accessibility-testing`, `compliance-scoping`, `ui-e2e-testing`, `release-readiness`, `cross-browser-and-mobile-testing`.
