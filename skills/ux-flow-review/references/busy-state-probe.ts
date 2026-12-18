// Run: npx playwright test busy-state-probe.ts   (set BASE_URL; adjust selectors)
// Proves: one spinner, on the pressed button, label and width kept, button disabled,
// neighbor untouched. Captures screenshots right after the click and after settling.
import { test, expect } from '@playwright/test';

test('save button busy state', async ({ page }) => {
  await page.route('**/api/**', async (route) => {
    await new Promise((r) => setTimeout(r, 1500)); // slow the response so busy is observable
    await route.continue();
  });
  await page.goto(process.env.BASE_URL ?? 'http://localhost:3000');
  const save = page.getByRole('button', { name: 'Save' });
  const cancel = page.getByRole('button', { name: 'Cancel' });
  const before = await save.boundingBox();

  await save.click(); // real mouse click, not dispatchEvent
  await page.screenshot({ path: 'busy-right-after-click.png' });

  await expect(save).toBeDisabled();
  await expect(save).toContainText('Save'); // label kept
  expect(await save.boundingBox()).toEqual(before); // width and height kept
  await expect(page.locator('[role=progressbar], .spinner')).toHaveCount(1); // exactly one spinner
  await expect(save.locator('[role=progressbar], .spinner')).toHaveCount(1); // and it is on Save
  await expect(cancel.locator('[role=progressbar], .spinner')).toHaveCount(0); // never on a neighbor

  await expect(save).toBeEnabled({ timeout: 10_000 });
  await page.screenshot({ path: 'busy-settled.png' });
  await expect(page.getByRole('status')).toContainText(/saved/i); // short toast
});
