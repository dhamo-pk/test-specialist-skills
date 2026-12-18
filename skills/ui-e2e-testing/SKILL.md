---
name: ui-e2e-testing
description: "Design and write reliable browser end-to-end tests with Playwright: what belongs in E2E, role-based locators, web-first assertions, isolation, storageState login, API data setup, traces and parallelism. Use when writing or reviewing UI tests, deciding what to automate at E2E level, or fixing slow or fragile browser tests."
---

# UI end-to-end testing

Write a small, stable set of browser tests that cover real user journeys, with everything else pushed to lower levels.

## When to use

- A user journey needs automation, or an E2E suite is slow, fragile or too large.
- Not for: pixel comparison (use `visual-regression-testing`); WCAG checks (use `accessibility-testing`); browser and device coverage (use `cross-browser-and-mobile-testing`); diagnosing existing flaky failures (use `flaky-test-triage`).

## Inputs to gather

- The journeys, ranked by business value, and a running test environment URL.
- How to create users and data through an API or database seed. If none exists, state `Assumption:` and keep UI setup in a fixture, flagged for replacement.
- Existing selectors, `data-testid` convention and test framework. Never invent page elements: inspect the page or ask.

## Workflow

1. Decide the level. E2E only for: a critical journey crossing 3+ components, behaviour that needs a real browser, integration of front end and back end. Validation rules, formatting and calculations go to unit or API tests. Target: under 10% of tests are E2E; each runs under 30 seconds.
2. Write one journey per test, named as a user outcome ("guest completes checkout with a card").
3. Pick locators in this order: `getByRole` with name, `getByLabel`, `getByText`, `getByTestId`. Never CSS chains or XPath tied to layout. Selector checklist in [references/other-frameworks-and-review.md](references/other-frameworks-and-review.md).
4. Use web-first assertions that retry (`await expect(locator).toBeVisible()`, `toHaveText`, `toHaveURL`). Ban `waitForTimeout` and fixed sleeps; wait on a condition or a network response (`page.waitForResponse`).
5. Isolate: each test creates its own data with unique names, never relies on another test, and runs in a fresh browser context.
6. Log in once per worker or once per run via API, save with `storageState`, and reuse it. Keep one test that exercises the real login form.
7. Set up and tear down data through the API, not through the UI. UI is for the steps under test only.
8. Configure traces: `trace: 'on-first-retry'`, `screenshot: 'only-on-failure'`, `retries: 1` in CI only (retries hide flakiness locally). Run parallel with `fullyParallel: true`; shard in CI with `--shard=1/4`.
9. Keep page objects light: a class that wraps locators and one-line actions, no assertions inside, no inheritance trees.
10. Run the suite 5 times with `--repeat-each=5` on the new tests. Any failure is a defect to fix before merge.

## Output

Test file skeleton:

```ts
import { test, expect } from '@playwright/test';

test.use({ storageState: 'auth/user.json' });

test('member renames a project', async ({ page, request }) => {
  const project = await (await request.post('/api/projects', { data: { name: `p-${Date.now()}` } })).json();
  await page.goto(`/projects/${project.id}`);
  await page.getByRole('button', { name: 'Rename' }).click();
  await page.getByLabel('Project name').fill('Roadmap');
  await page.getByRole('button', { name: 'Save' }).click();
  await expect(page.getByRole('heading', { name: 'Roadmap' })).toBeVisible();
});
```

And a coverage table:

| Journey | Level (E2E / API / unit) | Why | Test file | Runtime |
|---|---|---|---|---|

## Quality checks

- [ ] Each E2E test maps to a journey in the table with a stated reason for the level.
- [ ] Zero `waitForTimeout`, zero index-based or layout-based selectors.
- [ ] Each test passes alone and in random order.
- [ ] Setup and cleanup use the API or seed, not UI clicks.
- [ ] Traces are enabled on failure.
- [ ] Passed `--repeat-each=5` with no failure.

## Pitfalls

- Asserting on text that changes with locale or data: use stable roles and seeded data.
- One giant test per feature: a failure then hides the rest. Split by outcome.
- Retries set high to get a green build: this masks race conditions.

## References

- [references/other-frameworks-and-review.md](references/other-frameworks-and-review.md): open when the project uses Cypress, Selenium or WebdriverIO, or when reviewing selectors and waits.
