# Stability and baselines

## playwright.config.ts
```ts
export default defineConfig({
  expect: { toHaveScreenshot: { maxDiffPixelRatio: 0.01, animations: 'disabled', scale: 'css' } },
  snapshotPathTemplate: '{testDir}/__screenshots__/{projectName}/{testFilePath}/{arg}{ext}',
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'], viewport: { width: 1280, height: 720 } } }],
});
```

## Generate baselines in the CI image
```bash
docker run --rm -v "$PWD":/work -w /work mcr.microsoft.com/playwright:v1.50.0-noble \
  npx playwright test --update-snapshots
```
Pin the image tag to the same version as `@playwright/test` in `package.json`.

## Noise sources and fixes
| Source | Fix |
|---|---|
| Web fonts still loading | Wait for `document.fonts.ready`; self-host fonts; fixed fallback stack |
| CSS animations, transitions | `animations: 'disabled'` or inject `* { transition: none !important }` |
| Carousels, video, canvas | Pause, set poster frame, or mask |
| Dates, relative time | Mock with `page.clock.setFixedTime(new Date('2025-01-15T10:00:00Z'))` |
| Scrollbars | Hide via `page.addStyleTag({ content: '::-webkit-scrollbar{display:none}' })` |
| Subpixel text differences by OS | Same OS image only; raise threshold slightly for text-heavy pages |
| Lazy images | Scroll into view and wait for `load`; or stub with a fixed image via `page.route` |
| Random data | Seed it or stub the API response |

## Review workflow
1. CI fails and uploads the HTML report as an artifact.
2. Reviewer opens the report, uses the side-by-side and slider views.
3. Intended change: run update job (manual workflow that commits new snapshots to the branch), re-review the image diff in the pull request.
4. Unintended: fix code. Noise: fix the test.
