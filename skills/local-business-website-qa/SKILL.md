---
name: local-business-website-qa
description: Audit and maintain a local service business website end to end - domain, DNS and email auth, security, mobile UX, Core Web Vitals, on-page and local SEO, Google Business Profile, reviews, tracking, lead capture, privacy and AI search visibility - with evidence per item and a priority list. Use when launching or taking over a client site, running the monthly website check, or asking why a site is not producing calls.
---

# Local business website QA

Turn a 150-item website checklist into a verified result: every item PASS, FAIL, N/A or BLOCKED with evidence, the top 5 fixes, and the single biggest "silent call-killer" (the fault that quietly stops leads).

## When to use

- Launching or taking over a site for a local service business (trades, clinics, salons, repair).
- The monthly maintenance pass, or after a redesign, migration or plugin update.
- The client says "the phone stopped ringing".

Not for: a deep accessibility audit (`accessibility-testing`), load testing (`performance-testing`), a privacy review of a full product (`gdpr-compliance-review`), or UI polish (`ui-visual-polish`).

## Inputs to gather

- Domain, CMS (WordPress or other), host, and who controls DNS and the registrar.
- Markets served: US, UK, EU or other. This switches region rules (SMS registration, cookie consent).
- Access: Google Search Console, Google Business Profile, analytics, call tracking, CRM, hosting panel, backup tool.
- Services and towns served, main phone number, booking or estimate flow.
- Mode: `launch`, `takeover` or `monthly`.

No access to a system: mark its items BLOCKED with the access needed, never PASS. Missing business facts: write `Assumption: ...` and ask the client.

## Workflow

1. **Scope.** Open [checklist](references/checklist.md). Keep items whose `When` matches the mode (L launch, M monthly, Q quarterly; takeover runs L and M). Mark N/A with a reason when an item does not apply: not WordPress, no US SMS, no EU or UK visitors, no ads.
2. **Back up first.** Before any change on the live site, take a backup, confirm it finished and note its name. No verified backup, no changes.
3. **Automated checks.** Run the scripts in [automated-checks](references/automated-checks.md): DNS and email auth, TLS and security headers, redirects and canonical host, robots and sitemap, Core Web Vitals field data, broken links. Paste the output as evidence.
4. **Real phone pass.** On a real phone over mobile data (not desktop emulation): tap-to-call from every template, primary CTA above the fold, menu reachable by thumb, the contact, estimate and booking journeys end to end. Screenshot each step.
5. **Lead path test.** Submit every form and booking with a tagged test lead (`QA-TEST <date>`). Confirm it arrives in the inbox, the CRM, the follow-up email or SMS, and missed-call text-back. Any lost or delayed lead is HIGH. Delete the test leads afterwards.
6. **Accounts and listings.** Check Search Console, Business Profile, NAP consistency, reviews and analytics conversions with the access gathered. Compare business facts across site, profile, schema and citations: name, address, phone, hours, services, areas.
7. **AI search check.** Ask two or three AI assistants and AI search engines "best <service> in <town>" and "what does <business> do". Record wrong facts and competitors named instead; fix facts at the source (site, profile, citations).
8. **Severity.** HIGH: loses or blocks leads, breaks email, security exposure, legal risk, site down or deindexed. MED: weakens ranking, speed or trust. LOW: polish. The silent call-killer is the HIGH item costing the most calls; estimate it with the client's average job value.
9. **Prioritise.** Top 5 fixes by (leads lost or risk) over effort. Every FAIL gets an owner and a due date; every deliberately skipped item gets a reason.
10. **Report and repeat.** Fill the output template, share it with the client, and re-test fixed items before marking them PASS.

## Output

```markdown
# Website QA: <business>, <domain>, <mode>, <date>
Summary: PASS n | FAIL n | BLOCKED n | N/A n | SKIPPED n
Silent call-killer: <item id, what it does, estimated lost jobs per month x job value>

## Top 5 fixes
| # | Item | Why it matters (leads, risk) | Effort | Owner | Due |
|---|---|---|---|---|---|

## Results
| ID | Check | Status | Severity | Evidence | Fix |
|---|---|---|---|---|---|

## Blocked and skipped
| ID | Reason | What unblocks it |
|---|---|---|

## Client operations
Monthly hours: <n>. Escalation contact (incl. evenings): <who>. Domain renews: <date>. Value of one lost job vs monthly fee: <x vs y>.
```

## Quality checks

- [ ] Every item in scope has a status; nothing left blank.
- [ ] Every PASS has evidence (output, screenshot or link), not memory.
- [ ] Phone checks were done on a real phone over mobile data.
- [ ] Every form and booking path received a tagged test lead, and the test leads were removed.
- [ ] BLOCKED items name the access needed; N/A and SKIPPED items give a reason.
- [ ] A backup was confirmed before any live change.
- [ ] Top 5 and the silent call-killer are tied to leads or risk, not to ease.

## Pitfalls

- Testing contact forms only in a desktop browser. Most local leads are mobile; a sticky banner covering the call button fails silently.
- Changing DNS and breaking client email. Copy every MX, SPF, DKIM and verification TXT record before moving nameservers.
- Staging indexed by Google, or production shipped with `noindex`. Check both every launch.
- Fake addresses or keyword-stuffed business names on the Business Profile: it gets suspended.

## References

- [checklist](references/checklist.md): open in step 1; every item with how to verify and the pass rule.
- [automated-checks](references/automated-checks.md): open in step 3; copy-paste commands for DNS, TLS, headers, redirects, robots, Core Web Vitals and links.
