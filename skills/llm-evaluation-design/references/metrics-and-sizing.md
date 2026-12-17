# Metrics and sample size

## Metric choice

| Output type | First choice | Fallback |
|---|---|---|
| Structured (JSON, SQL, code) | schema validation, execution, unit tests | field-level match |
| Classification or extraction | exact match, precision/recall/F1 per class | normalized string match |
| Short factual answer | normalized exact match or contains-all-facts | model grader with reference |
| Long free text | checklist of required facts plus forbidden claims, graded per item | pairwise model grader plus human spot check |
| Refusals | label expected refuse/answer, report both error directions | |

Report both error directions for any gate: false refusal rate and false answer rate.

## Confidence interval (Wilson), runnable

```python
from math import sqrt

def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z*z/n
    c = p + z*z/(2*n)
    m = z*sqrt(p*(1-p)/n + z*z/(4*n*n))
    return (c-m)/d, (c+m)/d

print(wilson(90, 100))  # about (0.826, 0.944)
```

## Paired comparison (McNemar exact)

```python
from scipy.stats import binomtest

b, c = 7, 2   # b: A pass B fail, c: A fail B pass
print(binomtest(b, b + c, 0.5).pvalue)  # small p: the versions differ
```

## Rough sizes

- Detect a 5 point change at about 90% pass rate with unpaired runs: about 500 cases per arm. Paired designs need fewer; check discordant pairs.
- Under 30 cases per slice: report counts, not percentages.
- With temperature above 0, run each case N=3 to 5 and treat the per-case pass fraction as the data; a case passing 2 of 3 is a flaky case worth reading.

## Dataset record

Keep one JSONL line per case: `id`, `input`, `expected` (or `checks`), `slice`, `failure_mode`, `source`, `added_on`, `reviewed_by`. Version the file; never edit a case in place, add a new id.
