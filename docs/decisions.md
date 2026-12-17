# Decisions

## D-001 Original skills, curated set (2026-12-17)

- The skills are written from scratch, not translated or adapted from any existing collection, so no third-party license or attribution applies.
- Curated: about 40 skills, with overlapping topics merged (for example, one `ui-e2e-testing` with tool notes instead of one skill per UI tool).
- Default tools named in examples: Playwright (browser E2E), k6 (load), pytest / Vitest (unit), Pact (consumer contracts).

## D-002 Validator as the quality gate (2026-12-17)

- `scripts/validate_skills.py` enforces the style guide. A skill is not done until it passes.
- Blocked words are stored as SHA-256 hashes so the words themselves never appear in the repo.

## D-003 Keeping skills up to date (2026-12-18)

- Weekly GitHub Action: Claude (Sonnet 5.5) improves 3 skills in rotation and opens a PR. Claude may only read, edit and run the validator; the workflow opens the PR, and a guard fails the run if anything outside the picked skills changed.
- Actions are pinned to commit SHAs. The repo is public, so Actions minutes are free (CI budget policy).
- Mac: a separate clone in `~/.claude/skill-sources/` feeds `~/.claude/skills/`, so installed skills always equal `main` and work in progress never reaches them. The sync script is copied outside the clone so a pull cannot change what launchd runs.

## Tech Debt Log

| Date | Item | Severity |
|------|------|----------|
