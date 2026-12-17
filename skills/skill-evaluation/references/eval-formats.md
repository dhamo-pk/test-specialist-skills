# Eval formats and snippets

## Layout

```
evals/<skill>/
  triggers.jsonl     one prompt per line
  tasks/<id>.json    prompt, inputs, assertions
  check.py           tier 1 assertions
  runs/<version>/<date>/<case>-<n>.md   raw outputs
  results.md
```

## triggers.jsonl

```json
{"id":"t01","prompt":"Our skill never fires when I ask to tidy up its description","should_trigger":true,"kind":"implicit"}
{"id":"n07","prompt":"Check this skill for curl | sh","should_trigger":false,"kind":"near-miss","belongs_to":"skill-security-review"}
```

Kinds: explicit (names the skill), implicit (describes the need), near-miss (sibling's job), unrelated.

## Task case

```json
{
  "id": "c03",
  "prompt": "Review this SKILL.md and fix it",
  "inputs": ["fixtures/bloated-skill/SKILL.md"],
  "tier1": ["has_heading:Findings", "table_columns:Location|Issue|Severity|Fix", "max_words:900"],
  "tier2": ["States an Assumption when no sibling skills were given", "Every High finding has replacement text"]
}
```

## Tier 1 checker

```python
import re, sys, json
def has_heading(t, h): return re.search(rf"^#+\s*{re.escape(h)}", t, re.M) is not None
def table_columns(t, cols): return all(c.strip() in t for c in cols.split("|"))
def max_words(t, n): return len(t.split()) <= int(n)
def run(case, out):
    res = {}
    for a in case["tier1"]:
        name, _, arg = a.partition(":")
        res[a] = globals()[name](out, arg)
    return res
```

## Activation metrics

```
precision = TP / (TP + FP)      # fired when it should
recall    = TP / (TP + FN)
```

Count a prompt as fired if the skill's name appears in the loaded-skills log, or if the transcript shows its SKILL.md was read.

## Run loop (adapt to your harness)

```bash
for case in tasks/*.json; do for n in 1 2 3 4 5; do
  <headless-agent-command> --prompt-file "$case" > "runs/$V/$(date +%F)/$(basename $case .json)-$n.md"
done; done
python check.py runs/$V/$(date +%F)
```

## Change verification table

| Case | Before (k/5) | After (k/5) | Verdict |
|------|-------------|------------|---------|
| c03 | 5 | 5 | unchanged |
| c07 | 5 | 3 | regression, blocks |
| c09 | 1 | 4 | improved |

A case that flips between runs on the same version has a noise band of 1 to 2 out of 5; treat deltas inside it as unproven and raise N to 10.
