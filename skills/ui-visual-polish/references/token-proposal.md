# Turning measurements into tokens

Start from the distinct values the script printed. Defaults below are judgment calls; change them with a stated reason.

## Type scale
- Keep 5 to 7 sizes. Map each observed size to the nearest step: caption 12, small 14, body 16, lead 18, h3 20, h2 24, h1 32 (px; use rem in code).
- Weights: 400 body, 500 labels and buttons, 600 headings. Anything else is a finding.
- Line height: 1.5 body, 1.2 to 1.3 headings.

## Spacing (4/8 scale)
- Steps: 4, 8, 12, 16, 24, 32, 48, 64. Observed values off this list (for example 10, 14, 18) move to the nearest step.
- Gap inside a component 4 to 8, between components 16, between sections 32 to 48.

## Radius
- Three or four values: 4 (inputs, chips), 8 (buttons, cards), 12 to 16 (dialogs), 999 (pills). Everything else maps to one of them.

## Color roles
- Name roles, not hues: text, text-muted, surface, surface-raised, border, accent, accent-text, danger, success. Each has a light and a dark value.
- Count distinct text colors on screen: more than 4 neutrals is a finding.
- Check each role pair for 4.5:1 text and 3:1 UI parts, in both themes.

## Control sizes
- One height per size: small 32, default 40, large 48. Icon buttons draw 32 with a 40 to 44 hit area (padding or pseudo-element).
- Date field about 12ch, number about 6ch, postal or short codes about 10ch.

## Delivery
- Define tokens once (CSS custom properties or the design-token file the project already uses), replace literals with a codemod or search, then rerun the audit. Report counts before and after.
