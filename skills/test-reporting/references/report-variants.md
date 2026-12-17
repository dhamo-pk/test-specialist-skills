# Report variants and metric hygiene

## Daily status (under 120 words)

```markdown
**Status:** Green | Amber | Red  **Build:** 
**Done:** areas executed, count passed/failed
**Next:** areas planned today
**Blockers:** what, since when, who can unblock
**New S1/S2:** id - one line
```

## Useful metrics

| Metric | Why it helps | Caveat |
|--------|--------------|--------|
| Not-run in high-risk areas | Direct risk signal | Needs a risk list |
| Open S1/S2 age in days | Shows stuck fixes | Needs consistent severity |
| Defect escape count (found in production vs in test) | Shows test gap | Lags by weeks |
| Fix verification backlog | Fixes not yet retested | Reset each build |

## Metrics to drop or reframe

- Total test case count: replace with coverage of top risks.
- Defects found per tester: encourages gaming; drop.
- Pass rate without denominator: always show executed/planned too.
- Automation percentage: report automated coverage of the top 10 risks instead.
