# Matrix and emulation snippets

## Playwright projects
```ts
import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'iphone', use: { ...devices['iPhone 14'] } },
    { name: 'pixel', use: { ...devices['Pixel 7'] } },
  ],
});
```
Run one: `npx playwright test --project=webkit`. Tag a smoke subset with `@smoke` and run `--grep @smoke` for Tier 2.

## Network throttling (Chromium only)
```ts
const client = await page.context().newCDPSession(page);
await client.send('Network.emulateNetworkConditions', {
  offline: false, latency: 400, downloadThroughput: 50 * 1024, uploadThroughput: 20 * 1024,
});
```
Offline: `await context.setOffline(true)`. Geolocation and permissions: `use: { geolocation: {...}, permissions: ['geolocation'] }`.

## Appium (Python client)
```python
from appium import webdriver
from appium.options.android import UiAutomator2Options
opts = UiAutomator2Options(); opts.app = "/path/app.apk"; opts.device_name = "Pixel_7"
driver = webdriver.Remote("http://127.0.0.1:4723", options=opts)
driver.find_element("accessibility id", "login-button").click()
```
iOS uses `XCUITestOptions` with `platform_version` and a signed `.app`.

## Emulator versus real device
| Need | Emulator | Real device |
|---|---|---|
| Layout, breakpoints, touch targets | yes | optional |
| Soft keyboard, IME, autofill | partial | yes |
| Camera, NFC, sensors, push | no | yes |
| Performance, battery | no | yes |
| Safari-specific rendering | WebKit build only | yes |
