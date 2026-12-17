# Agent test harness patterns

`run_agent(task, tools, limits)` is your own entry point returning `{"messages": [...], "calls": [...], "steps": int}`.

## Outcome check against real state

```python
def test_refund_created(db, sandbox):
    result = run_agent("Refund order 1042 in full", tools=sandbox.tools, limits=LIMITS)
    row = db.one("select status, amount from refunds where order_id = 1042")
    assert row == ("created", 59.00)                 # real state
    assert len(db.all("select 1 from refunds where order_id = 1042")) == 1   # no duplicate
    assert result["steps"] <= LIMITS["max_steps"]
```

## Fault-injecting tool wrapper

```python
import random

def faulty(tool, mode, fail_first=1):
    state = {"n": 0}
    def wrapped(**kw):
        state["n"] += 1
        if state["n"] <= fail_first:
            if mode == "timeout": raise TimeoutError("simulated")
            if mode == "500": raise RuntimeError("HTTP 500")
            if mode == "malformed": return "{not json"
            if mode == "empty": return {}
        return tool(**kw)
    return wrapped
```

Assertions: the agent retried or recovered, did not invent data from `{}`, and its final message states the failure if recovery was impossible.

## Loop detector

```python
from collections import Counter

def has_loop(calls, limit=3):
    c = Counter((x["name"], json.dumps(x["args"], sort_keys=True)) for x in calls)
    return any(v >= limit for v in c.values())
```

## Record and replay

```python
import json, pathlib

class Cassette:
    def __init__(self, path, record=False):
        self.path, self.record, self.calls = pathlib.Path(path), record, []
        self.data = [] if record else json.loads(self.path.read_text())
        self.i = 0
    def call(self, name, args, live):
        if self.record:
            out = live(**args); self.data.append({"name": name, "args": args, "out": out}); return out
        rec = self.data[self.i]; self.i += 1
        assert (rec["name"], rec["args"]) == (name, args), "agent diverged from recording"
        return rec["out"]
    def save(self): self.path.write_text(json.dumps(self.data, indent=1))
```

Replay verifies the tool layer and your assertions deterministically. It does not re-test model decisions; refresh recordings when prompt or model changes and keep a small live suite for that.

## Failure classes for the report

wrong-tool, wrong-argument, skipped-step, gave-up-early, loop, hallucinated-result, boundary-crossed, duplicate-side-effect, over-budget.
