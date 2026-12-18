---
name: gdpr-compliance-review
description: "Review a product for GDPR and ePrivacy readiness and write tests for it: data inventory and ROPA, lawful basis, consent and cookies, data subject rights end to end, retention, processors, transfers, breach drill, PII in logs and test data. Use when preparing a privacy review, a DPIA, a launch in the EU, or an audit."
---

# GDPR compliance review

Produce a gap table and runnable checks for the privacy behaviour of a product. This is engineering and QA support, not legal advice; a DPO or lawyer must confirm conclusions. Status checked 2026-12-18: the GDPR digital omnibus changes (proposed 19 Nov 2025) are not law; current rules apply. Re-verify at the sources in [references/gdpr-sources-and-tests.md](references/gdpr-sources-and-tests.md).

## When to use

- A feature collects or shares personal data, a DPIA may be needed, a customer sends a privacy questionnaire, or an EU launch is planned.
- Not for: deciding which frameworks apply (use `compliance-scoping`); security controls in depth (use `security-testing`, `auth-testing`); building safe test datasets (use `test-data-design`).

## Inputs to gather

- Architecture and data flows, a list of stores, third parties and SDKs, cookie and tag inventory, retention settings, existing ROPA, DPAs, DPIAs and privacy notice.
- A staging environment with test accounts. Never run rights or deletion tests on real customer data.
- Missing item: write `Assumption:` and continue; never invent systems or vendors.

## Workflow

1. Build the data inventory: data item, purpose, source, storage, recipients, retention, lawful basis (Art. 6; Art. 9 for special categories). This is the ROPA (Art. 30). Flag any item without purpose or basis.
2. Check DPIA triggers (Art. 35): large-scale special categories, systematic monitoring, profiling with significant effect, new technology. Any trigger without a DPIA is High.
3. Privacy by design and default (Art. 25): defaults collect the minimum; optional fields are optional; analytics off until consent.
4. Consent and cookies: load the site in a clean browser profile, record network calls before any choice. Non-essential cookies, tags and requests before consent = High. "Reject all" must be as easy as "Accept all" (same layer, same prominence). Withdrawal must work and stop tags.
5. Data subject rights, end to end on staging, with a clock: access, rectification, erasure, portability, restriction, objection. Deadline is one month (extendable by two for complexity, with notice). Verify erasure reaches backups policy, search indexes, analytics and each processor.
6. Retention: each store has a period and a deletion job; run the job in staging and prove rows are gone.
7. Processors (Art. 28): DPA signed, sub-processors listed, security terms present.
8. Transfers (Chapter V): for each non-EEA recipient record the mechanism: adequacy (for the US, certification under the EU-US Data Privacy Framework), or SCCs plus a transfer impact assessment.
9. Breach readiness (Art. 33-34): detection source, internal escalation, supervisory authority notice within 72 hours of awareness, user notice when high risk. Run a tabletop drill and time it.
10. PII hygiene: search logs, error trackers, analytics events and test fixtures for emails, phone numbers and IDs.

Example PII log scan: `grep -rEn "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}" ./logs | head`

## Output

```markdown
## Scope and assumptions
## Data inventory (ROPA draft)
| Data item | Purpose | Lawful basis | Store | Recipients | Retention |
|---|---|---|---|---|---|
## Gap table
| Requirement / article | Current state | Evidence | Gap | Severity | Owner | Fix |
|---|---|---|---|---|---|---|
## Test cases
| Id | Area | Steps | Expected | Result |
|---|---|---|---|---|
## Rights test log
| Request | Sent | Completed | Days | Systems checked |
|---|---|---|---|---|
## Open questions for DPO
```

Severity default: High = unlawful processing, pre-consent tracking or missed deadline; Medium = missing documentation; Low = wording.

## Quality checks

- [ ] Every data item has purpose, basis and retention.
- [ ] Cookie test records requests before consent, with a HAR or screenshot as evidence.
- [ ] Each rights request has a measured duration against one month.
- [ ] Erasure checked in processors, search and analytics, with the backup treatment stated.
- [ ] Each international transfer names its mechanism.
- [ ] No real personal data used or pasted into the report.
- [ ] "Not legal advice" and the date checked appear in the report.

## Pitfalls

- Testing consent in a browser that already has a saved choice: use a fresh profile.
- Claiming consent as the basis for everything: contract, legal obligation or legitimate interest often fit; consent must be freely given and withdrawable.
- Forgetting derived copies: exports, data lake, support tool, email provider.

## References

- [references/gdpr-sources-and-tests.md](references/gdpr-sources-and-tests.md): open for detailed test cases per right, cookie test commands, and official sources.
- Related: `compliance-scoping`, `test-data-design`, `security-testing`, `auth-testing`, `release-readiness`, `llm-evaluation-design`, `ai-safety-testing`, `agent-testing`, `accessibility-testing` (consent banners must be accessible).
