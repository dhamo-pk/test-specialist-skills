# Other frameworks and review checklist

## Same ideas, other tools

| Idea | Playwright | Cypress | Selenium (WebDriver) | WebdriverIO |
|---|---|---|---|---|
| Role/label locator | `getByRole`, `getByLabel` | `@testing-library/cypress`: `findByRole` | Locate by `aria-label` or id; no role API in core | `$('aria/Save')` |
| Auto-wait assertion | `expect(loc).toBeVisible()` | `cy.get(sel).should('be.visible')` | `WebDriverWait` with `expected_conditions` | `await expect($(sel)).toBeDisplayed()` |
| Wait for network | `page.waitForResponse` | `cy.intercept(...).as('x'); cy.wait('@x')` | Poll for the UI result; no built-in network wait | `browser.mock` or poll |
| Reuse login | `storageState` | `cy.session()` | Inject cookies after API login | `browser.setCookies` after API login |
| Trace on failure | `trace: 'on-first-retry'` | video and screenshots on fail | Screenshot in teardown hook | Screenshot in `afterTest` |
| Parallel | `fullyParallel`, `--shard` | Cypress Cloud or split by spec | Grid, pytest-xdist, TestNG | `maxInstances` |

Selenium note: set no implicit wait and use explicit waits only; mixing both gives unpredictable timeouts.

## Selector and wait review checklist
- Selector is a role, label, text or test id. Flag `div > div:nth-child(3)`, generated class names (`css-1x2y3`), and XPath with indexes.
- Duplicate matches handled by scoping to a region (`page.getByRole('dialog').getByRole('button', ...)`), not by `.first()` unless order is the thing under test.
- No `sleep`, `waitForTimeout`, `cy.wait(2000)`, `Thread.sleep`.
- Assertions are retrying ones; no `expect(await loc.isVisible()).toBe(true)` (one-shot, races).
- Navigation waits on URL or heading, not on `networkidle`.
- Animations disabled in test config where the product allows it.
- Test data unique per run; clock or date mocked where the UI shows relative time.
- Third-party widgets (maps, chat) stubbed with `page.route`.
