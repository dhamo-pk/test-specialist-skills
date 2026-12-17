# Exploration heuristics

## Tours

| Tour | What to do | Typical finds |
|------|------------|---------------|
| CRUD | Create, read, update, delete one entity, then re-read after each step in a second session | Stale views, orphaned children, soft-delete leaks |
| Boundaries | Min, max, min-1, max+1, empty, whitespace only | Off-by-one, silent truncation |
| Interruptions | Back button, refresh, double click, close tab, kill network mid-save, session expiry | Duplicate records, lost drafts |
| Configuration | Change locale, timezone, currency, feature flag, role, browser language | Hard-coded formats, missing translations |
| Data types | Unicode, emoji, RTL text, 10k characters, SQL and HTML metacharacters, negative and decimal numbers, leap day | Encoding bugs, injection, rounding |
| Time | Midnight rollover, DST change, past and future dates, two users editing at once | Race conditions, wrong day |
| Permissions | Repeat key actions as each role and while logged out; guess other users' ids in URLs | Missing authorisation checks |
| Landmark | List the 5 key features, then visit them in different orders | Order-dependent state |
| Money | Follow a value end to end: entry, calculation, display, export, email | Rounding, currency mismatch |

## Quick boundary data

- Strings: `""`, `" "`, 1 char, max length, max+1, `'` and `"`, `<script>`, `Ünïcödé`, `😀`, 255 and 256 chars.
- Numbers: 0, -1, 0.1+0.2 style decimals, 2147483647, 2147483648, 1e21, `NaN` text.
- Dates: 1970-01-01, 2038-01-19, 2024-02-29, 2025-12-31 23:59:59, timezone offsets of +14 and -12.
- Files: 0 bytes, max size +1 byte, wrong extension with right content, double extension.

## Interruption recipes

- Browser devtools: throttle to Offline during a submit, then restore.
- Open the same form in two tabs, save in A, then save in B.
- Let the session token expire (or delete the cookie) before pressing Save.
