# Screen reader pass

## Setup
- macOS: VoiceOver (Cmd+F5) with Safari. Rotor: Ctrl+Option+U for headings, links, landmarks, form controls.
- Windows: NVDA (free) with Firefox or Chrome. Elements list: NVDA+F7. Browse mode versus focus mode switches automatically on form fields.
- Mobile: VoiceOver on iOS Safari, TalkBack on Android Chrome, swipe navigation.

## Script per journey
1. Load the page. Is the title announced? Does the first heading make sense?
2. List headings and landmarks. Can you jump to main content in one step?
3. Move through the first form. For each control hear: name, role, state (required, invalid, expanded, checked).
4. Submit with errors. Is the error announced without moving manually (live region or focus moved to summary)? Does focus land somewhere useful?
5. Open a dialog or menu. Is focus moved inside, background inert, and the title announced? On close does focus return?
6. Trigger a dynamic update (toast, search results count). Is it announced once, politely (`aria-live="polite"`), not repeatedly?
7. Tables: header cells announced with data cells; charts have a text alternative or data table.
8. Images: informative images have alt text that states the purpose; decorative have `alt=""`.
9. Links and buttons: name makes sense out of context; no "click here"; links open new windows only when announced.

## Record
Note screen reader, browser, version, and the exact announcement heard for each failure. Announcements differ across reader and browser pairs, so one pair is not proof for all.
