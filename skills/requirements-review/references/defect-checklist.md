# Requirement defect checklist

| Code | Class | Trigger | Example question |
|------|-------|---------|------------------|
| AMB | Ambiguity | Vague adjective, pronoun with two referents, "and/or" | "Which of 'admin' or 'owner' can delete?" |
| GAP | Missing behavior | No invalid, empty, denied or failure path | "What happens when the payment provider times out?" |
| CON | Conflict | Two statements give different values or owners | "R2 says 30 days retention, R7 says 90. Which wins?" |
| UNT | Untestable | Subjective, unobservable or unbounded | "What measurable result means 'intuitive'?" |
| IMP | Implicit assumption | Unstated precondition, locale, timezone, role | "Is the cutoff in UTC or the user's timezone?" |
| DEP | Hidden dependency | Relies on another team, flag, data or service | "Which service owns the rate table, and is it versioned?" |

## Phrases that need a number or list

| Phrase | Ask for |
|--------|---------|
| fast, quickly, responsive | metric, percentile, load, device/network |
| large, many, few | exact limit and what happens at limit plus one |
| supports, handles | list of formats, versions, locales |
| etc., and so on | the full closed list |
| user-friendly, intuitive | task success rate or a named usability check |
| secure | named controls (authn, authz, encryption at rest) |
| should, may | mandatory yes/no |
| recently, soon, periodically | duration or schedule |

## Acceptance criterion smells

- Verb is not observable ("system understands", "is aware").
- Result lacks a value ("an error is shown" without which message or code).
- Several outcomes in one sentence joined by "and". Split them.
- Only the happy path is described.
- Criterion restates the implementation ("uses a Redis cache") instead of behavior.

## Given/When/Then rewrite pattern

```
Given <state or precondition with concrete data>
When  <one actor action or event>
Then  <observable result with value, code or message>
And   <side effect that can be checked: record, event, email>
```

One When per scenario. If there are two, split the scenario.

## Mandatory-gap sweep (per behavior)

1. Invalid input: wrong type, too long, empty, special characters.
2. Empty or zero state: no records, first use.
3. Permission: unauthenticated, wrong role, wrong tenant.
4. Dependency failure: timeout, 5xx, partial response, retry.
5. Concurrency: two users, double submit, stale data.
