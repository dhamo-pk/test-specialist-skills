# Test specialist skills

52 agent skills for QA and test engineering, compliance (EU first), UX polish and skill engineering: planning, test design, API, UI, security, performance, data, test-suite health, AI and LLM quality, reporting and release workflows, and reviewing, evaluating and security-checking skills themselves.

Each skill is a folder with a `SKILL.md` (the entry point) and, where useful, `references/` files the agent opens only when needed. All skills follow [docs/skill-style-guide.md](docs/skill-style-guide.md).

## Install

Claude Code reads skills from `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).

```bash
# all skills, linked so updates in this repo apply right away
for d in skills/*/; do ln -sfn "$PWD/$d" ~/.claude/skills/"$(basename "$d")"; done

# or copy a single skill into a project
cp -R skills/api-testing /path/to/project/.claude/skills/
```

## Catalog

| Area | Skills |
|------|--------|
| Planning and design | `requirements-review`, `test-strategy`, `risk-based-testing`, `test-design-techniques`, `test-case-writing`, `test-oracle-design`, `property-based-testing`, `requirements-to-tests` (workflow) |
| API, security, UI | `api-testing`, `api-contract-testing`, `auth-testing`, `security-testing`, `ui-e2e-testing`, `visual-regression-testing`, `accessibility-testing`, `cross-browser-and-mobile-testing`, `mcp-server-testing` |
| Performance, reliability, data, suite health | `performance-testing`, `resilience-testing`, `data-migration-validation`, `data-pipeline-testing`, `test-data-design`, `flaky-test-triage`, `test-suite-review`, `regression-test-selection`, `ci-test-optimization` |
| AI quality | `llm-evaluation-design`, `llm-judge-design`, `llm-output-testing`, `rag-evaluation`, `ai-safety-testing`, `agent-testing`, `ai-generated-code-review` |
| Compliance (EU first, not legal advice) | `compliance-scoping`, `gdpr-compliance-review`, `soc2-readiness`, `iso27001-readiness`, `eu-ai-act-compliance`, `eu-cybersecurity-compliance` (NIS2, DORA, CRA), `european-accessibility-act` |
| UX and UI polish | `ui-visual-polish`, `ux-flow-review` |
| Client websites | `local-business-website-qa` (launch, takeover and monthly checks for local service business sites) |
| Skill engineering | `skill-authoring-review`, `skill-evaluation`, `skill-security-review` |
| Reporting and workflows | `exploratory-testing`, `bug-reporting`, `root-cause-analysis`, `test-reporting`, `release-readiness` (workflow), `pr-quality-review` (workflow) |

## Keep skills up to date

**On your Mac:** `scripts/mac-sync/install.sh` clones this repo to `~/.claude/skill-sources/`, links every skill into `~/.claude/skills/` and schedules a daily `git pull` (09:00 and at login) with launchd. New skills are linked automatically; renamed or removed ones are reported in `~/Library/Logs/test-specialist-skills-sync.log`, never deleted. To stop it: `launchctl bootout gui/$(id -u)/local.test-specialist-skills.sync`.

**On GitHub:** `.github/workflows/improve-skills.yml` runs every Monday. A free OpenRouter model reviews 3 skills in rotation with `skill-authoring-review` (`scripts/improve_skills.py`); only edits that pass the validator are kept, and the workflow opens a pull request. Nothing merges without a human review. Run it by hand from the Actions tab, optionally naming the skills. Needs an `OPENROUTER_API_KEY` repository secret; free models cost nothing. To change models, set a repository variable `OPENROUTER_MODELS` (comma-separated, first available wins).

## Check the skills

```bash
python3 scripts/validate_skills.py          # style and structure of every skill
python3 -m unittest discover -s tests       # tests for the validator
```

The validator checks frontmatter, required sections, length, English-only text, no em or en dashes, no placeholders and that every relative link resolves.

## License

MIT. See [LICENSE](LICENSE).
