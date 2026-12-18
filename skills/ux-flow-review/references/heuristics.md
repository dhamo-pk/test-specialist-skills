# Heuristics and flow checklist

## Nielsen's 10 usability heuristics, as questions
1. Visibility of system status: does the user always see loading, saving, saved and failed?
2. Match with the real world: are labels the user's words, with no internal codes?
3. User control and freedom: can they cancel, undo, go back without losing typed data?
4. Consistency and standards: one pattern per job (error, confirm, empty, busy)?
5. Error prevention: confirm destructive actions, constrain inputs, disable impossible actions with a reason?
6. Recognition over recall: known data prefilled and visible, options listed rather than remembered?
7. Flexibility and efficiency: search, filters, sorting, keyboard paths, sensible defaults?
8. Aesthetic and minimalist design: only what the stage needs, no repeated data?
9. Help users recover from errors: plain language, what went wrong, how to fix, field focused?
10. Help and documentation: hints at the point of need, empty states that say what to do next?

Record a heuristic finding only with a concrete screen and step.

## Case checklist per rule
- Prefill: for each form after the first, list known values (name, e-mail, phone) and check each is carried and editable.
- Focus on load: press a key right after load; text must land in the first field or search.
- Lists: type in search, apply a filter, sort each column twice, change rows per page, go to the last page, add an item, delete the last item of a page.
- Loading: throttle the network (DevTools Slow 3G); no empty list, no layout jump when data arrives. Turn on reduced motion; skeleton shimmer and top bar must not animate.
- Busy: click Save; one spinner on Save only, width unchanged, button disabled. Click a neighbor during the wait; nothing fires twice.
- Errors: submit empty, submit invalid, force a server failure, go offline. Each shows the chosen pattern; in a multi-step form the error step opens and the field has focus.
- Position: after Delete or Next, check what sits under the pointer; it must not be another destructive action.
- Popups: open a dropdown inside a dialog; it must render above and flip up near the bottom. Scroll the dialog; dropdown stays. Press arrow keys; nothing closes. Type in a field, open a popover, press Escape; only the popover closes and the text stays.
- Confirm: delete and send each ask first and name the object.
- Words: create 0, 1 and 2 items; check plurals and that every summary count equals the list.
- Dates and language: switch language; every label, toast, date and validation message follows. Check time zone against a known timestamp. Every date shows a year.
- Input methods: repeat the primary action with mouse only, keyboard only, and touch emulation.

## Vitals
- CLS at most 0.1, INP at most 200 ms (75th percentile). Find shifts with the Performance panel's Layout Shift track; reserve space for images, banners and late data.

## Sources (checked 2026-12-18)

- Core Web Vitals thresholds (INP good at 200 ms or less, CLS good at 0.1 or less, judged at the 75th percentile): https://web.dev/articles/vitals
- How the thresholds were defined: https://web.dev/articles/defining-core-web-vitals-thresholds
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Nielsen's 10 usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
