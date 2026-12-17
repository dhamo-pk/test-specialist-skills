# Scales and depth

## Likelihood (1-5)

| L | Meaning | Typical evidence |
|---|---------|------------------|
| 1 | Rare | Stable code, no change in 6 months, well covered |
| 2 | Unlikely | Minor change, mature tech |
| 3 | Possible | Moderate change or integration |
| 4 | Likely | Large change, complex logic, past defects here |
| 5 | Almost certain | New tech, rewrite, repeated incidents |

## Impact (1-5)

| I | Meaning | Examples |
|---|---------|----------|
| 1 | Cosmetic | Typo, spacing |
| 2 | Minor | Workaround exists, few users |
| 3 | Significant | Core feature degraded, support load |
| 4 | Major | Wrong money or data for many users, SLA breach |
| 5 | Severe | Data loss or exposure, legal or safety harm, outage |

## 1-3 variant (small scopes)

L: 1 unlikely, 2 possible, 3 likely. I: 1 minor, 2 significant, 3 severe. Bands: 6-9 High, 3-4 Medium, 1-2 Low.

## Depth by band

| Band | Depth | What it means |
|------|-------|---------------|
| High | Deep | Boundary and decision-table cases, negative paths, automation at unit and API level, exploratory session, regression in CI, non-functional check if relevant |
| Medium | Standard | Happy path plus main negatives, automation of the primary flow, one exploratory pass if time allows |
| Low | Light | Smoke check, rely on existing regression, no new cases unless defect found |

## Residual risk statement template

"After the planned testing, the following remain untested or lightly tested: <list>. The risk is <consequence> with likelihood <L>. Accepted by <role> on <date>. Revisit if <trigger>."

## Churn hotspot commands

```bash
git log --since=3.months --name-only --pretty=format: | sort | uniq -c | sort -rn | head -20
git shortlog -sn --since=3.months -- path/to/module
```

High churn plus high complexity plus past defects pushes L to 4 or 5.
