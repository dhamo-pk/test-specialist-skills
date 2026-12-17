# Decisions

## D-001 Original skills, curated set (2026-12-17)

- The skills are written from scratch, not translated or adapted from any existing collection, so no third-party license or attribution applies.
- Curated: about 40 skills, with overlapping topics merged (for example, one `ui-e2e-testing` with tool notes instead of one skill per UI tool).
- Default tools named in examples: Playwright (browser E2E), k6 (load), pytest / Vitest (unit), Pact (consumer contracts).

## D-002 Validator as the quality gate (2026-12-17)

- `scripts/validate_skills.py` enforces the style guide. A skill is not done until it passes.
- Blocked words are stored as SHA-256 hashes so the words themselves never appear in the repo.

## D-003 Keeping skills up to date (2026-12-18)

- Weekly GitHub Action: a free OpenRouter model improves 3 skills in rotation and the workflow opens a PR (user choice 2026-12-18: free models over a paid Anthropic key). Defaults: `z-ai/glm-5.3:free`, then `nvidia/nemotron-3-ultra-550b-a55b:free`, then `openrouter/free`. The model gets no tools: one request per skill returns JSON with changed files; only `.md` files inside that skill are written, edits failing the validator get one fix attempt and are otherwise reverted, and a workflow guard fails the run if anything else changed.
- Free models change often and may log prompts; acceptable because the repo is public. Override with the `OPENROUTER_MODELS` repo variable.
- Actions are pinned to commit SHAs. The repo is public, so Actions minutes are free (CI budget policy).
- Mac: a separate clone in `~/.claude/skill-sources/` feeds `~/.claude/skills/`, so installed skills always equal `main` and work in progress never reaches them. The sync script is copied outside the clone so a pull cannot change what launchd runs.

## Tech Debt Log

| Date | Item | Severity |
|------|------|----------|
