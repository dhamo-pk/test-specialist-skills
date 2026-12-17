# Impact analysis setup

## Path-to-suite mapping file (convention-based, lowest effort)

`test-map.yml`:

```yaml
rules:
  - paths: ["src/payments/**", "db/migrations/*payment*"]
    run: ["tests/payments", "-m payments"]
  - paths: ["src/auth/**"]
    run: ["tests/auth", "tests/api/test_sessions.py"]
  - paths: ["package.json", "pnpm-lock.yaml", ".github/workflows/**", "tests/conftest.py"]
    run: ["ALL"]
always: ["-m smoke"]
```

Resolver sketch:

```python
import fnmatch, subprocess, yaml

changed = subprocess.check_output(["git", "diff", "--name-only", "origin/main...HEAD"], text=True).split()
cfg = yaml.safe_load(open("test-map.yml"))
selected, full = set(cfg["always"]), False
for rule in cfg["rules"]:
    if any(fnmatch.fnmatch(f, p) for f in changed for p in rule["paths"]):
        if "ALL" in rule["run"]:
            full = True
        selected.update(rule["run"])
unmatched = [f for f in changed if not any(fnmatch.fnmatch(f, p) for r in cfg["rules"] for p in r["paths"])]
print("FULL" if full or unmatched else " ".join(sorted(selected)))
```

Unmatched files default to the full suite so a new directory cannot silently skip tests.

## Coverage-based test impact

Python (per-test contexts):

```bash
coverage run --context=test -m pytest          # use dynamic_context = test_function in .coveragerc
coverage json --show-contexts -o cov.json
```

Then select tests whose contexts include a changed file with a changed line number from `git diff -U0`. `pytest-testmon` does this automatically: `pytest --testmon`.

JavaScript: `vitest related src/changed.ts --run` or `jest --findRelatedTests src/changed.ts`.

Java: JaCoCo per-test with the `jacoco-maven-plugin` and a listener, or Gradle Develocity predictive test selection.

## Risk tags

| Tag | Meaning | Applied to |
|---|---|---|
| `smoke` | fast, critical path, under 5 min total | login, create order, health checks |
| `payments`, `auth`, `data-write` | business-critical flows | tests of those flows |
| `recent-defect` | area with a fix in the last 90 days | add on bug fix, remove after 90 days |
| `slow` | over 60 s | nightly only unless impacted |

pytest: register markers in `pyproject.toml` (`markers = ["smoke", "payments"]`) and run `pytest -m "smoke or payments"`.

## Dependency graph queries

```bash
npx nx graph --affected --base=origin/main --file=affected.json
bazel query 'kind(".*_test", rdeps(//..., set(//svc/payments:lib)))'
pnpm --filter "...[origin/main]" test              # pnpm workspace: changed packages and dependents
gradle test --continue -PchangedModules=payments   # custom property mapped in settings
```

## Decision table: scope by change type

| Change | Scope | Full suite |
|---|---|---|
| Docs, comments | smoke | no |
| One module, internal | module + dependents + smoke | no |
| Public API or event schema | module, all consumers, contract tests, smoke | if more than 2 consumers fail to map |
| DB migration | data-layer suite, flows reading the table, migration rollback test | yes before release |
| Dependency or runtime upgrade | all | yes |
| CI or build config | all | yes |
| Feature flag default flip | flows behind the flag, both states | no |

## Selection log (use to improve the mapping)

| Date | Change | Selected | Escaped bug? | Missing mapping added |
|---|---|---|---|---|
