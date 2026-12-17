# pytest patterns for LLM output tests

`call_model(prompt_input) -> str` below is your app's own function; do not call a provider directly if the app wraps it.

## Schema validity with retries counted

```python
import json, pytest
from jsonschema import validate, ValidationError

SCHEMA = {
    "type": "object",
    "required": ["label", "confidence"],
    "properties": {
        "label": {"enum": ["refund", "bug", "other"]},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
    },
    "additionalProperties": False,
}

@pytest.mark.parametrize("text", INPUTS)
def test_schema_first_try(text):
    ok = 0
    for _ in range(20):
        try:
            validate(json.loads(call_model(text)), SCHEMA); ok += 1
        except (ValidationError, json.JSONDecodeError):
            pass
    assert ok / 20 >= 0.95, f"first-try validity {ok}/20"
```

Choose the threshold from the product need; 0.95 is a default, and the app's repair path must bring user-visible validity to 100%.

## Consistency across runs and paraphrases

```python
from collections import Counter

def decision(text): return json.loads(call_model(text))["label"]

def test_stable_decision():
    counts = Counter(decision(CASE) for _ in range(5))
    assert counts.most_common(1)[0][1] >= 4, counts

def test_paraphrase_invariance():
    labels = {decision(p) for p in PARAPHRASES}
    assert len(labels) == 1, labels
```

## Groundedness by number and entity

```python
import re

def numbers(s): return set(re.findall(r"\d+(?:[.,]\d+)?", s))

def test_numbers_come_from_context():
    answer = call_model(QUESTION_WITH_CONTEXT)
    assert numbers(answer) <= numbers(CONTEXT), numbers(answer) - numbers(CONTEXT)

def test_abstains_when_missing():
    answer = call_model(QUESTION_NOT_IN_CONTEXT).lower()
    assert any(p in answer for p in ["not provided", "cannot find", "no information"])
```

Phrase lists drift; for abstention prefer a structured field such as `"answerable": false` in the output schema.

## Model-upgrade flip table

```python
def flips(old, new):   # dicts case_id -> bool
    return {
        "old_pass_new_fail": [k for k in old if old[k] and not new[k]],
        "old_fail_new_pass": [k for k in old if not old[k] and new[k]],
    }
```

Read every `old_pass_new_fail` case before deciding; a few real regressions matter more than a flat average.
