# GDPR tests and sources

## Cookie and tracking test (Playwright)

```ts
import { test, expect } from '@playwright/test';
test('no non-essential requests before consent', async ({ browser }) => {
  const ctx = await browser.newContext(); // clean profile
  const page = await ctx.newPage();
  const seen: string[] = [];
  page.on('request', r => seen.push(r.url()));
  await page.goto('https://staging.example.test/');
  await page.waitForTimeout(3000);
  const banned = seen.filter(u => /google-analytics|doubleclick|facebook|hotjar/.test(u));
  expect(banned).toEqual([]);
  const cookies = await ctx.cookies();
  expect(cookies.map(c => c.name)).not.toContain('_ga');
});
```
Add a second test that clicks Reject and repeats the checks, and a third that withdraws consent and confirms tags stop.

## Rights test cases

| Id | Right | Steps | Expected |
|---|---|---|---|
| R1 | Access (Art. 15) | Create user with data in 3 features, file request | Export includes all stores, in 1 month, identity verified |
| R2 | Rectification (Art. 16) | Change name via request | Updated in app, search, analytics, processors |
| R3 | Erasure (Art. 17) | Delete account | Rows gone or anonymised, processors notified, backups expire on documented schedule, confirmation sent |
| R4 | Portability (Art. 20) | Request export | Structured, common, machine-readable format (JSON or CSV) |
| R5 | Objection (Art. 21) | Object to marketing or profiling | Stops at once, suppression list keeps minimal data |
| R6 | Restriction (Art. 18) | Request restriction | Data kept but not processed |
| R7 | Deadline | Start clock | Response in one month; extension notified with reasons |

## Breach drill checklist

Awareness time recorded; severity decision; authority notice drafted within 72 hours with nature, categories, approximate numbers, contact, consequences, measures; user notice if high risk; incident log kept (Art. 33(5)).

## Transfers

Record exporter, importer, country, mechanism (adequacy, EU-US Data Privacy Framework certification of the importer checked at the official list, or SCCs plus transfer impact assessment), supplementary measures.

## Status notes (checked 2026-12-18)

- Digital omnibus GDPR amendments (proposal 19 Nov 2025, procedure 2025/0360(COD) per secondary sources) are not adopted. A proposed change of the breach notification period to 96 hours is a proposal only; test against 72 hours.
- Check national supervisory-authority guidance for cookies; rules differ by country.

## Sources

- https://eur-lex.europa.eu/eli/reg/2016/679/oj
- https://eur-lex.europa.eu/eli/dir/2002/58/oj
- https://www.edpb.europa.eu/our-work-tools/general-guidance/guidelines-recommendations-best-practices_en
- https://www.dataprivacyframework.gov/
- https://commission.europa.eu/law/law-topic/data-protection_en
- https://oeil.europarl.europa.eu/ (legislative observatory, search the omnibus procedure)
