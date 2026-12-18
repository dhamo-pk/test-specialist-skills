# Per-screen polish checklist

Walk each screen at 390, 1280 and 1600 px. Mark pass, fail or blocked (with reason).

## Layout
- [ ] No horizontal scroll at any width.
- [ ] No empty band taller than a quarter of the viewport.
- [ ] Cards in one row within about 30% height of each other.
- [ ] No empty column beside a tall one; content reflows or fills.
- [ ] Desktop uses the width: no centered narrow card holding a list.
- [ ] Last button, tabs, filters and table end share one right edge.
- [ ] Sticky header is opaque; content never shows through or in a gap above it.

## Lists and tables
- [ ] Row height near 44 px (table) or 56 px (list).
- [ ] Name and context on one line, detail below in small text, actions at right.
- [ ] Last column absorbs leftover width; numbers right-aligned, text left-aligned.
- [ ] No chart that repeats the table beside it; no second block with the same data.
- [ ] Empty state is one short block, not a full-height void.

## Controls
- [ ] One input, one select or typeahead, one button style per variant.
- [ ] No browser-default select, link underline style or focus ring.
- [ ] Focus style is visible on every control, in both themes.
- [ ] Icon buttons about 32 px with a 40 to 44 px hit area.
- [ ] Icons come from one set and mean one thing per module.
- [ ] Field widths fit content (date, number).
- [ ] One progress bar style.

## Type and color
- [ ] Sizes and weights come from the scale; no stray one-off values.
- [ ] Muted text still meets 4.5:1.
- [ ] Dark mode: no white patches, no invisible borders, same contrast.

## Evidence
- [ ] Screenshot per width saved with route and theme in the filename.
- [ ] Script output attached; counts before and after recorded.

## Sources (checked 2026-12-18)

- WCAG 2.2, 2.5.8 Target Size (Minimum), 24 by 24 CSS px at level AA; 2.5.5 uses 44 by 44: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- WCAG 2.2 full text: https://www.w3.org/TR/WCAG22/
