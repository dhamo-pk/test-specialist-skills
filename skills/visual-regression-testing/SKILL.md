---
name: visual-regression-testing
description: "Add and maintain screenshot comparison tests with Playwright toHaveScreenshot: decide when it pays off, manage baselines, mask dynamic regions, set thresholds, stabilise fonts and animations, and review diffs. Use when UI appearance must not change unintentionally, or when screenshot tests are noisy or ignored."
---

# Visual regression testing

Catch unintended visual changes with a small number of stable screenshot tests and a clear review process for diffs.

## When to use

- Design system components, marketing pages, emails or charts where layout and styling are the product.
- Not for: functional journeys (use `ui-e2e-testing`); contrast, focus and labels (use `accessibility-testing`); differences between browsers and devices as a goal (use `cross-browser-and-mobile-testing`).

## Inputs to gather

- Pages or components to cover and why a visual change would hurt (brand, layout bug history).
- CI runner OS and browser versions. If unknown: `Assumption:` Linux container with the Playwright image, and say so.
- Dynamic content: dates, ads, avatars, carousels, live data.

## Workflow

1. Decide fit. Worth it when the page is stable, high-visibility and layout-critical. Skip pages dominated by live data, or areas under heavy redesign. Default scope: 10 to 30 screenshots, not hundreds.
2. Prefer component or element screenshots over full pages: smaller, less noisy, easier to review.
3. Make the page deterministic before capture: seeded data, `page.clock` or mocked date, `animations: 'disabled'`, `caret: 'hide'`, wait for fonts (`await page.evaluate(() => document.fonts.ready)`) and images.
4. Mask what you cannot control: `mask: [page.locator('.avatar'), page.locator('[data-testid=timestamp]')]`. Keep masks small; a big mask hides real bugs.
5. Set thresholds explicitly. Defaults to start from: `maxDiffPixelRatio: 0.01` for full pages, `maxDiffPixels: 0` to 50 for components. Tighten after a week of stable runs; never loosen to turn a red build green without a review.
6. Generate and compare baselines only in the CI environment or its Docker image. Local macOS or Windows renders fonts differently and will not match.
7. Store baselines in git next to the test (`*-snapshots/`), one set per project and OS name. Update with `npx playwright test --update-snapshots` in a dedicated commit that contains only baseline changes.
8. Review every diff in the pull request: open the expected, actual and diff images from the report (`npx playwright show-report`). Decide per image: intended change (approve), bug (fix), noise (stabilise the test).
9. Track noise: if a test fails without a code change twice in 20 runs, fix its determinism or delete it.

## Output

```ts
import { test, expect } from '@playwright/test';

test('pricing card matches baseline', async ({ page }) => {
  await page.goto('/pricing');
  await page.evaluate(() => document.fonts.ready);
  await expect(page.getByTestId('pricing-card')).toHaveScreenshot('pricing-card.png', {
    animations: 'disabled',
    mask: [page.getByTestId('promo-countdown')],
    maxDiffPixelRatio: 0.01,
  });
});
```

Diff review record:

| Screenshot | Diff cause | Decision (approve / fix / stabilise) | Reviewer |
|---|---|---|---|

See [references/stability-and-baselines.md](references/stability-and-baselines.md) for config and CI snippets.

## Quality checks

- [ ] Each screenshot has a stated reason a visual change would matter.
- [ ] Baselines were generated in the CI image, not on a developer laptop.
- [ ] Animations, caret and dynamic regions are handled and masks are minimal.
- [ ] Thresholds are explicit with a reason for any non-default.
- [ ] A baseline update commit contains no code changes.
- [ ] Every diff in the change has a decision recorded.

## Pitfalls

- Approving diffs in bulk: the check then protects nothing. Review each image.
- Full-page screenshots of long pages: small shifts change everything below. Use element shots.
- Different browser versions between runs: pin the Playwright version and image tag.

## References

- [references/stability-and-baselines.md](references/stability-and-baselines.md): open when setting up config, Docker or fixing flaky screenshots.
