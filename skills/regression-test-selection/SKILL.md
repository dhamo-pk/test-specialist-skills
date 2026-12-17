---
name: regression-test-selection
description: Choose which tests to rerun for a change using diff-to-module impact analysis, dependency graphs, coverage-based test impact, risk tags and an always-run smoke set, and decide when the full suite is required. Use when a change needs a regression plan, when PR test runs are too slow, or when asked what to retest.
---

# Regression Test Selection

Pick the smallest test set that still catches regressions from a given change, with an explicit rule for when to run everything.

## When to use

- A PR, hotfix or release candidate needs a defensible regression scope.
- The full suite is too slow to run on every commit.
- A reviewer asks "what could this change break".

Not for: deciding priorities across a whole product (use `risk-based-testing`), speeding up the pipeline mechanics (use `ci-test-optimization`), or releasing sign-off (use `release-readiness`).

## Inputs to gather

- The change: diff, commit range or PR link; changed files, config, schema, dependency or infrastructure edits.
- Test inventory: how tests map to modules (folders, tags, coverage data), and suite runtimes per level.
- Risk context: business-critical flows, recent defect hotspots. Missing: state `Assumption:` payments, auth and data writes are critical and say so.
- Coverage data per test if available (`coverage.py` contexts, `nyc`, JaCoCo per-test).

## Workflow

1. **Classify the change** by blast radius:
   - docs, comments, formatting only: smoke set only
   - single module, internal logic: that module's tests plus direct dependents
   - shared library, API contract, schema, config, build or dependency version: wide impact, go to step 5
2. **Map diff to modules.** `git diff --name-only origin/main...HEAD`, group by package or service. For monorepos use the build graph: `nx affected -t test --base=origin/main`, `bazel query "rdeps(//..., set(<changed targets>))"`, or `pytest --testmon`.
3. **Expand to dependents.** Walk the dependency graph one level up (callers) and one level down for contract boundaries (what the module calls and whether its behaviour or schema changed). Stop at two levels unless the module is a shared library.
4. **Add tests by coverage.** If per-test coverage exists, select every test that executed any changed line or function (test impact analysis). If not, select by naming, folder or tag convention and state the lower confidence.
5. **Add risk-based extras:** tests tagged for the touched critical flow (`@payments`, `@auth`), tests of recently defective areas (default: bug fixed in the last 90 days), and negative or boundary tests for changed validation.
6. **Always run the smoke set:** 5-15 fast tests (under 5 minutes total, default) covering login, the primary create/read flow and health of each service.
7. **Decide full suite.** Run all tests when any of these holds: dependency or runtime version bump, build or CI config change, shared test utility or fixture change, database migration, release branch cut, no coverage or graph data and the change is not trivially local, or the selected set is above 60% of the suite anyway. Also run the full suite nightly regardless.
8. **State what is not run and why** with the residual risk. Pair selection with a periodic full run so mapping errors surface.
9. **Feed back:** when a bug escapes that an unselected test would have caught, add the missing mapping or tag.

## Output

```markdown
# Regression plan: <change id>
## Change summary
Files changed: N | Modules: list | Class: local / shared / wide
## Selection
| Test group | Why selected (rule) | Count | Est. minutes |
|---|---|---|---|
(smoke, module, dependents, coverage-impacted, risk-tagged)
## Full suite required? yes/no - rule triggered
## Not run
| Group | Reason | Residual risk |
|---|---|---|
## Commands
```

Command skeleton:

```bash
git diff --name-only origin/main...HEAD > changed.txt
npx nx affected -t test --base=origin/main            # JS monorepo
pytest --testmon -m "smoke or payments"               # Python, impact plus tags
mvn -pl <changed-module> -amd test                    # Maven: module and dependents
```

## Quality checks

- [ ] Every selected group names the rule that selected it.
- [ ] The smoke set is included even for tiny changes.
- [ ] Shared code, schema, config and dependency changes trigger a wider scope or the full suite.
- [ ] Unselected areas are listed with residual risk.
- [ ] Confidence is stated (coverage-based, graph-based or convention-based).
- [ ] A scheduled full run backs the selection.

## Pitfalls

- Trusting file-to-test naming when behaviour crosses modules via events, config or database triggers.
- Coverage maps from an old commit. Regenerate weekly or on every merge to main.
- Skipping tests of consumers when only a provider's response shape changed; see `api-contract-testing`.

## References

- [references/impact-analysis.md](references/impact-analysis.md): open when setting up test impact tooling, risk tags, or a path-to-suite mapping file.
