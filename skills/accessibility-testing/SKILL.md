---
name: accessibility-testing
description: Test web accessibility against WCAG 2.2 AA with automated scans (axe-core, Lighthouse) plus manual keyboard, focus, screen reader and contrast passes, and write a report with criterion numbers. Use when auditing a page or component, adding axe to Playwright, or reviewing a UI change for accessibility.
---

# Accessibility testing

Combine automated scans with a fixed manual pass, because automated tools find only roughly 30 to 40 percent of WCAG issues.

## When to use

- A page, form or component is new or changed; an accessibility audit or compliance statement is needed.
- Not for: pixel differences (use `visual-regression-testing`); browser and device coverage (use `cross-browser-and-mobile-testing`).

## Inputs to gather

- URLs or components in scope, target level (default WCAG 2.2 AA), and key user journeys.
- Browsers and assistive technology available. If unknown: `Assumption:` Chrome with axe, VoiceOver on macOS, NVDA on Windows.
- Whether the page needs login or seeded state.

## Workflow

1. Automated scan per page state (default, error, open dialog, loaded list): add `@axe-core/playwright` (code below) with tags `wcag2a`, `wcag2aa`, `wcag21aa`, `wcag22aa`. Run Lighthouse accessibility as a second opinion: `npx lighthouse URL --only-categories=accessibility`.
2. Treat every automated violation as real until shown to be a false positive. Record rule id, selector and criterion.
3. Keyboard pass: unplug the mouse. Tab and Shift+Tab through the page; every control reachable (2.1.1), no trap (2.1.2), order matches visual order (2.4.3), focus always visible (2.4.7, 2.4.11), Enter/Space activate, Escape closes dialogs, focus returns to the trigger.
4. Structure pass: one `h1`, no skipped heading levels, landmarks (`main`, `nav`), page `title` and `lang` set (3.1.1), skip link works (2.4.1).
5. Forms pass: every input has a programmatic label (1.3.1, 3.3.2), errors are text, tied with `aria-describedby`, announced, and say how to fix (3.3.1, 3.3.3); required state not by colour only; autocomplete attributes for personal data (1.3.5); no redundant re-entry (3.3.7).
6. Visual pass: text contrast 4.5:1, large text and UI components 3:1 (1.4.3, 1.4.11); zoom to 200 percent and reflow at 320 CSS px with no horizontal scroll (1.4.4, 1.4.10); spacing override does not clip (1.4.12); target size at least 24 by 24 CSS px (2.5.8).
7. Screen reader pass on the 2 or 3 main journeys with [references/screen-reader-script.md](references/screen-reader-script.md): names, roles, states and live-region announcements make sense with the screen off.
8. Media and motion: captions (1.2.2), no autoplay over 5 seconds without a pause control (2.2.2), `prefers-reduced-motion` honoured, no flashing over 3 per second (2.3.1).
9. Report, ranking by user impact: blocker (task impossible), serious, moderate, minor.

## Output

```markdown
## Scope: <pages, states, tools, date>
## Findings
| Id | Criterion (number + name) | Level | Where (URL, selector) | How found (axe / keyboard / SR / visual) | Impact | Fix | Severity |
|---|---|---|---|---|---|---|---|
## Passed checks (brief)
## Not tested and why
```

```ts
import AxeBuilder from '@axe-core/playwright';
test('checkout has no detectable a11y violations', async ({ page }) => {
  await page.goto('/checkout');
  const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
  expect(results.violations).toEqual([]);
});
```

## Quality checks

- [ ] Every finding cites a criterion number and name.
- [ ] Both automated and manual methods are recorded, and "axe passed" is not stated as "accessible".
- [ ] Non-default states (errors, dialogs, menus) were scanned.
- [ ] Keyboard pass covered the full journey, not only the first screen.
- [ ] Each finding has a concrete fix.
- [ ] Untested areas are listed.

## Pitfalls

- Adding `aria-label` everywhere: wrong or redundant ARIA is worse than none. Use native elements first.
- Disabling an axe rule to get green: record it as an accepted risk with an owner instead.
- Testing only the happy state: error messages are where most form failures live.

## References

- [references/screen-reader-script.md](references/screen-reader-script.md): open when doing the screen reader pass.
