---
name: ux-flow-review
description: "Review user flows and interaction behavior in a real browser: prefilled known data, loading and busy states, one error pattern, popup stacking, confirmations, plurals, dates, layout shift and responsiveness, with a Nielsen heuristic pass and per-journey pass/fail. Use when reviewing a feature end to end, before release sign-off, or when an app feels clumsy or fails silently."
---

# UX flow review

Judge how the product behaves, not how it looks: walk every journey per role on a deployed non-prod build and record pass, fail or blocked for each case.

## When to use

- A feature or release needs a flow and interaction review with evidence.
- Users report double clicks, lost input, silent failures, or popups behaving oddly.
- Not for: spacing, type, radii and density (use `ui-visual-polish`); WCAG conformance (use `accessibility-testing`); scripted regression automation (use `ui-e2e-testing`); open-ended hunting without a rule list (use `exploratory-testing`); browser and device coverage (use `cross-browser-and-mobile-testing`).

## Inputs to gather

- Roles and their journeys, the deployed non-prod URL, accounts per role, and the list of changed states.
- Seed data per case (see `test-data-design`): empty, one item, 100+ items, long text, error-producing input.
- If a role or environment is missing: `Assumption:` name it, mark dependent cases blocked, never count them as passes.

## Workflow

1. List journeys per role, then expand each into cases (one per rule below that applies). A sample is not a review: cover every changed state.
2. Drive the app with real mouse clicks as well as keyboard. Synthetic events can skip the bugs real clicks hit.
3. After each click that triggers work, screenshot immediately (busy state) and again once it settles. Use [references/busy-state-probe.ts](references/busy-state-probe.ts) to automate this.
4. Apply the rules below to every screen on the path. Record the result per case.
5. Run the heuristic pass from [references/heuristics.md](references/heuristics.md) on each journey.
6. Measure CLS and INP on the main screens (field data if available, else Lighthouse or the web-vitals library). Budgets: CLS at most 0.1, INP at most 200 ms at the 75th percentile.
7. File each failure with `bug-reporting` quality steps; group repeats of one cause.

## Rules

- **Never ask what the app knows.** Carry data between steps, prefill known values (editable), ask only what the stage needs. Example: reset-password opens with the e-mail already typed.
- **Start ready.** Cursor lands in the first field, or in search on list pages.
- **Lists** have search, filters, sortable columns, pagination with a rows-per-page choice, and a clear Add action.
- **Loading.** Never show an empty list before data arrives: skeletons plus a slim top progress bar; honor `prefers-reduced-motion`.
- **Busy state.** Exactly one spinner, on the pressed button, replacing its icon. Label and width stay, button disabled, no spinner on a neighbor.
- **Feedback.** Short toast on save; offer the next step after create.
- **One error pattern.** Inline at the field, a form summary, or a toast, chosen once. A multi-step form jumps to the step with the error and focuses the field. Nothing fails silently.
- **Nothing moves under the finger.** After an action, the next control must not land where the pressed one was.
- **Popups.** Stacking order: sticky < dropdown < modal < popover < toast. Lists inside dialogs render above them and flip up when there is no room. They do not close on their own scroll or on arrow keys. Escape closes only the innermost popup and never loses typed text. Panels are opaque.
- **Confirm** destructive and sending actions first, naming the object and consequence.
- **Words and numbers.** Real plurals ("1 item", "2 items"). Counts on summaries are computed from the list behind them, not typed. One date format, always with the year, in the user's time zone. Everything translated into the chosen language; no internal codes, ids or enum names shown to end users.

## Severity

- HIGH: blocks or misleads a user (data hidden, wrong action possible, silent failure, lost input).
- MED: wrong or confusing (inconsistent pattern, wrong count, untranslated text).
- LOW: polish.

## Output

```markdown
## Scope: <build URL, roles, browsers, widths, date>
## Journey: <role> - <goal>
| Case | Step and rule | Expected | Actual | Evidence (screenshot after click / settled) | Result (pass/fail/blocked) | Severity |
|---|---|---|---|---|---|---|
### Heuristic pass
| Heuristic | Finding | Severity |
|---|---|---|
## Vitals: CLS <n>, INP <n> ms per screen
## Blocked cases and reason
## Summary: <passed>/<failed>/<blocked> per journey
```

## Quality checks

- [ ] Every journey was walked in a real browser on a deployed non-prod build.
- [ ] Each changed state has a case; blocked cases name the reason and are not counted as passes.
- [ ] Busy-state screenshots exist right after the click and after settling.
- [ ] Mouse and keyboard were both used.
- [ ] Each failure has severity, evidence and a repeatable step list.
- [ ] Counts, plurals, dates and language were checked on every list and summary.

## Pitfalls

- Reviewing only the happy path: errors, empty and slow states hold most findings.
- Counting a case as passed because it was not reachable: mark it blocked.
- Fixing one screen's error style: choose one pattern and apply it app-wide.

## References

- [references/heuristics.md](references/heuristics.md): open for the Nielsen pass and a flow checklist per rule.
- [references/busy-state-probe.ts](references/busy-state-probe.ts): open to capture and assert the pressed-button busy state.
