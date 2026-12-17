# Review checklist

## Test quality signals

| Smell | Check | Fix |
|-------|-------|-----|
| Weak assertion | Test only asserts "no error" or a truthy value | Assert exact output or state change |
| Sleep | `sleep(`, `waitForTimeout(` | Wait on a condition or inject a clock |
| Shared data | Test depends on records created by another test | Create data in the test or fixture |
| Over-mocking | Mock returns the value being asserted | Use a fake or real collaborator at the boundary |
| Vague name | `test1`, `works` | Name the behavior and condition |
| Loosened test | Assertion weakened or test skipped in this PR | Treat as blocking until explained |

## Risk area prompts

- Migration: reversible? Run on production-sized data? Old and new code both work during rollout?
- Auth: negative test for each role not allowed? Direct object reference by id tested?
- Money: rounding rule, currency, idempotent retry tested?
- Concurrency: two simultaneous requests tested, lock or unique constraint present?
- Config and flags: default off? Both states tested? Removal plan?
- Public API: old clients still work? Contract tests updated?
- Dependency bump: changelog read, lockfile diff scanned for transitive changes?

## Useful commands

```bash
git diff --stat origin/main...HEAD
git diff -U0 origin/main...HEAD -- 'src/**'
git diff origin/main...HEAD -- '*test*' | grep -E '^-.*(assert|expect)'   # removed assertions
```
