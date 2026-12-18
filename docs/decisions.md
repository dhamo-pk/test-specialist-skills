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

## D-004 Compliance and UX skills (2026-12-18)

- 7 compliance skills, EU first (GDPR, NIS2, DORA, CRA, AI Act, EAA) plus SOC 2 and ISO 27001. Each says it is not legal advice, carries "Status checked 2026-12-18" and lists official sources; dates must be re-verified before advising.
- Facts that move: AI Act high-risk dates were postponed by Regulation (EU) 2026/1744 (Annex III 2 Dec 2027, Annex I 2 Aug 2028); the GDPR digital omnibus is still a proposal (skills test against the 72 hour breach rule); EN 301 549 v4.1.1 (WCAG 2.2) not yet cited in the Official Journal on the check date.
- Re-check these skills at least every 6 months or when one of these laws changes.
- 2 UX skills built on the owner's UX rules, written generally (no project or personal details, repo is public).

## Tech Debt Log

| Date | Item | Severity |
|------|------|----------|
| 2026-12-18 | Several compliance facts are from secondary sources (NIS2 transposition count, DORA reporting hours, EAA transitional periods); re-verify at the official source | LOW |
