# Test case review checklist

Score each case 0 (fail) or 1 (pass). Report the failing rule per case.

| # | Rule | Fail signal |
|---|------|-------------|
| 1 | Single behavior | Title contains "and", or two different failures possible |
| 2 | Unique ID, stable | Duplicate or renumbered ID |
| 3 | Title states result | Title is only a feature name ("Login") |
| 4 | Preconditions verifiable | "System is ready", "user exists" with no data |
| 5 | Steps atomic | One step with several actions or "navigate and fill the form" |
| 6 | Concrete data | "Enter valid email" instead of a value or a named fixture |
| 7 | Expected observable | "Works", "correct", "as designed" |
| 8 | Expected specific | No value, message, code or state |
| 9 | Independent | Needs case X to have run first |
| 10 | Traced | No requirement ID |
| 11 | Priority matches risk | P1 on a cosmetic case, P3 on a money flow |
| 12 | Not a duplicate | Same precondition, input class and expected as another case |

Set verdict: Accept when at least 90% of rules pass across the set and no P1 case fails rules 1, 7, 8 or 10.

## Anti-pattern rewrites

| Weak | Better |
|------|--------|
| "Check login works" | "Valid user logs in -> lands on /dashboard with name in header" |
| "Enter invalid password" | "Enter password `wrong-pass-1` for user `qa_user_01`" |
| "Error shown" | "Message 'Invalid credentials' shown; password field cleared; no session cookie set" |
| "Verify data saved" | "Reload page; row 'Acme' present in list with status Active" |
| "Test with large file" | "Upload 25.1 MB file when limit is 25 MB -> rejected with 413" |

## Dedup procedure

1. Build a table of case ID, precondition state, input class, expected result.
2. Sort by the triple; cases with identical triples are candidates.
3. Keep the one with the clearest steps; merge any unique trace tags into it; retire others (do not reuse IDs).

## Naming and tagging

- ID prefix per area: `AUTH`, `CART`, `PAY`.
- Tags: `@smoke`, `@regression`, `@P1`, technique tags, requirement ID.
- Type: functional, negative, boundary, security, accessibility, performance.
