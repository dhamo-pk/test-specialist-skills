# Severity and priority

Severity is the technical and user impact. Priority is how soon the business wants it fixed. They can differ.

## Severity

| Level | Definition | Example |
|-------|------------|---------|
| S1 Critical | Data loss or corruption, security breach, system down, no workaround | Orders charged twice; admin page open without login |
| S2 Major | Core feature fails, workaround is costly or partial | Cannot save profile on Safari; export returns empty file |
| S3 Minor | Non-core feature wrong, easy workaround | Sort order wrong on a secondary list |
| S4 Trivial | Cosmetic or wording, no functional effect | Misaligned icon, typo |

## Priority

| Level | Meaning | Example |
|-------|---------|---------|
| P1 | Fix now, blocks release or live users | Checkout down |
| P2 | Fix in current cycle | S2 bug on a main flow |
| P3 | Schedule | Minor bug on a rarely used page |
| P4 | Backlog | Cosmetic |

High severity, low priority: crash in a feature used by one internal user per year.
Low severity, high priority: wrong company name on the home page before a launch.

## Rewrite example

Before: `Login not working`
After: `Login: 401 returned for valid credentials when password contains "&"` with steps using the exact account role, request ID `<id from response header>`, frequency `5 of 5`, severity S2, workaround "reset password without the character".
