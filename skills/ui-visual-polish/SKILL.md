---
name: ui-visual-polish
description: "Make an existing screen look finished and consistent by measuring it, not eyeballing it: screenshots at 390, 1280 and 1600 px, a DOM script for type, color, radius, spacing and control sizes, and white space hole detection. Use when a UI looks uneven, sparse or inconsistent, before a design sign-off, or when fixing visual debt app-wide."
---

# UI visual polish

Turn "it looks off" into measured findings, then fix the pattern once in a shared component or token so every screen improves.

## When to use

- A built screen has gaps, uneven cards, mixed fonts or radii, or phone-style layouts stretched onto desktop.
- You need a findings table with numbers before a redesign or a polish sprint.
- Not for: catching unintended change after the fact (use `visual-regression-testing`); contrast, focus and labels as a compliance audit (use `accessibility-testing`); flows, busy states and error handling (use `ux-flow-review`); device matrix planning (use `cross-browser-and-mobile-testing`).

## Inputs to gather

- URLs or routes in scope, login or seeded data needed, and the shared component and token locations in the code.
- Whether a design system or token file exists. If unknown: `Assumption:` tokens are not yet defined, so propose them.
- Light and dark themes in scope. Never invent screens or data; use what the build serves.

## Workflow

1. Capture each screen at 390, 1280 and 1600 px wide (full page, light theme, then dark if supported) after fonts and data have loaded.
2. Run the measuring script [references/dom-audit.ts](references/dom-audit.ts) per screen and width. It lists distinct font sizes, weights, colors, radii, spacing values and control heights, plus holes and edge misalignment.
3. Judge the numbers with the rules below. Defaults are judgment calls; state any change you make.
4. Log each breach as a finding with the measured value and target. Group repeats of one cause into a single finding that names the shared fix.
5. Propose tokens and scales from what the audit found, merging near-duplicates ([references/token-proposal.md](references/token-proposal.md)).
6. Fix at token or shared-component level, never per screen. Rerun the script; the distinct-value counts must drop.
7. Compare before and after screenshots with `visual-regression-testing`, and approve each diff on purpose.

## Rules and thresholds

- **No white space holes.** Rows and cards size to content. Side-by-side cards differ in height by at most about 30%. No empty column beside a tall one. An empty area above about a quarter of the viewport is a finding.
- **Density.** Table rows about 44 px, list rows about 56 px. Name and context on one line, detail small below, actions at the right. No tall full-width card per item. No centered phone-style card on desktop.
- **One right edge.** The last button, tabs, filters and table end share one right edge; the last column takes the leftover width.
- **Fields fit content.** Date about 12ch, number about 6ch, not full width.
- **One scale each.** One type scale, one 4/8 px spacing scale, one radius set. Use tokens, not one-off values. Rule of thumb: at most 6 to 8 font sizes, 3 to 4 radii, and every spacing value a multiple of 4.
- **One component per job.** One input, one select or typeahead, one button, one progress bar style. Branded controls: no browser-default select, link or focus ring, and a visible focus style.
- **Sticky headers are opaque**, with no see-through gap where content shows behind.
- **Icons.** Consistent set per module. Icon buttons about 32 px with a 40 to 44 px hit area (WCAG 2.2 target size minimum is 24 px, criterion 2.5.8).
- **Contrast** per WCAG 2.2: text 4.5:1, large text and UI parts 3:1 (1.4.3, 1.4.11). Dark mode must pass the same, with no unthemed leftovers.
- **No duplicate data.** Remove a chart that repeats a table; never show a table's data in a second block.

## Output

```markdown
## Scope: <routes, widths, themes, build, date>
## Findings
| Id | Screen | Width | Finding | Measured | Target | Fix (token or shared component) | Severity |
|---|---|---|---|---|---|---|---|
## Token and scale proposal
<type scale, spacing, radius, color roles, control heights>; merged from: <observed values>
## Before and after
| Screen | Width | Distinct sizes / radii / colors before | After | Screenshot diff decision |
|---|---|---|---|---|
```

Severity: HIGH hides content or breaks layout (overlap, clipped, see-through header, hole over a quarter of the viewport); MED breaches a rule visibly; LOW is polish.

## Quality checks

- [ ] Every finding has a measured value from the script or a screenshot box, not an opinion.
- [ ] All three widths were captured for each screen in scope.
- [ ] Each fix names a token or shared component, not a screen.
- [ ] Distinct-value counts were rerun after the fix and went down.
- [ ] Dark mode was checked, or its exclusion is stated.
- [ ] Before and after screenshots were reviewed one by one.

## Pitfalls

- Fixing the same gap on ten screens: change the shared card or table component once.
- Merging every near value blindly: pick the nearest scale step, then look at the screen.
- Measuring before data loads: holes and heights are wrong on skeletons.

## References

- [references/dom-audit.ts](references/dom-audit.ts): open to run the Playwright measuring script.
- [references/token-proposal.md](references/token-proposal.md): open when turning measurements into scales.
- [references/polish-checklist.md](references/polish-checklist.md): open for a per-screen pass beyond the script.
