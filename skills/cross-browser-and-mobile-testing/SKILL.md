---
name: cross-browser-and-mobile-testing
description: Plan a browser and device test matrix from analytics, cover responsive breakpoints, decide emulator versus real device, and test mobile-specific conditions such as throttled networks, interruptions, permissions, orientation and the soft keyboard. Use when planning browser or mobile coverage or investigating a bug that only occurs on specific browsers or devices.
---

# Cross-browser and mobile testing

Pick the smallest matrix that covers most real users and the real risks, then test what only mobile and other engines can break.

## When to use

- Planning browser and device coverage, a layout or feature fails on one browser, or a mobile app or responsive site is released.
- Not for: functional journeys on one browser (use `ui-e2e-testing`); pixel diffs (use `visual-regression-testing`); assistive technology (use `accessibility-testing`).

## Inputs to gather

- Analytics export: browser, OS version, device and viewport share for the last 90 days. If none: `Assumption:` use current global share and say so; never invent figures.
- Support policy (for example "last 2 versions of evergreen browsers, iOS and Android back 2 major versions").
- Features that depend on the platform: camera, geolocation, push, payments, file upload, WebGL, service workers.

## Workflow

1. Build the matrix from analytics: list engine and OS combinations by share, then take the top ones until 90 percent coverage (default threshold; state it). Always include one per engine: Chromium, WebKit (Safari, all iOS browsers), Gecko.
2. Split the matrix into tiers: Tier 1 gets the full regression suite on every merge; Tier 2 gets smoke tests nightly; Tier 3 (rare, old) gets a manual pass before major releases.
3. Define breakpoints from the CSS, not from device names. Test at each breakpoint edge (width -1, width, width +1) and at 320, 768, 1024, 1440 CSS px.
4. Run the same Playwright suite on engines via projects (see config in [references/matrix-and-emulation.md](references/matrix-and-emulation.md)): `chromium`, `firefox`, `webkit`, plus device descriptors such as `iPhone 14` and `Pixel 7`.
5. Use emulation for layout, touch events and viewport during development. Use real devices (own lab or a cloud farm) for anything involving: real keyboards and IME, camera, sensors, payments, performance, Safari quirks, battery or thermal behaviour.
6. Run the mobile conditions checklist in [references/mobile-conditions-checklist.md](references/mobile-conditions-checklist.md): network profiles (Offline, Slow 3G, flaky), interruptions (call, notification, low battery), permission prompts (allow, deny, deny forever), background and resume, orientation change, soft keyboard covering inputs.
7. For native or hybrid apps use Appium (UiAutomator2 for Android, XCUITest for iOS) with the same accessibility-id locators; keep native suites small.
8. Triage failures as engine bug, product bug or test issue. Record the engine, version and OS for each.

## Output

```markdown
## Coverage matrix (source: <analytics range or Assumption>)
| Tier | Browser / device | OS version | Share % | Real or emulated | Suite | Trigger |
|---|---|---|---|---|---|---|
## Cumulative coverage: <n>% (target 90%)
## Mobile conditions results
| Condition | Device | Expected | Actual | Pass/Fail |
|---|---|---|---|---|
## Defects
| Id | Engine/device | Steps | Expected | Actual |
|---|---|---|---|---|
```

## Quality checks

- [ ] Matrix cites its data source or an explicit `Assumption:`.
- [ ] Each engine appears at least once.
- [ ] Every row says real or emulated and why.
- [ ] Breakpoint edges were tested, not only mid values.
- [ ] Each mobile condition has a result or a reason it was skipped.
- [ ] Defects include browser version and OS.

## Pitfalls

- Treating Chrome device mode as iOS coverage: it does not run WebKit. Use Playwright `webkit` or a real iPhone.
- Testing every test on every browser: the cost grows with no new coverage. Use tiers.
- Ignoring the iOS rule that all iOS browsers use WebKit: Chrome on iPhone is not Chromium.

## References

- [references/matrix-and-emulation.md](references/matrix-and-emulation.md): open when writing Playwright projects or Appium capabilities.
- [references/mobile-conditions-checklist.md](references/mobile-conditions-checklist.md): open when running mobile-specific conditions.
