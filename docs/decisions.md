# Decisions

## D-001 Original skills, curated set (2026-12-17)

- The skills are written from scratch, not translated or adapted from any existing collection, so no third-party license or attribution applies.
- Curated: about 40 skills, with overlapping topics merged (for example, one `ui-e2e-testing` with tool notes instead of one skill per UI tool).
- Default tools named in examples: Playwright (browser E2E), k6 (load), pytest / Vitest (unit), Pact (consumer contracts).

## D-002 Validator as the quality gate (2026-12-17)

- `scripts/validate_skills.py` enforces the style guide. A skill is not done until it passes.
- Blocked words are stored as SHA-256 hashes so the words themselves never appear in the repo.

## Tech Debt Log

| Date | Item | Severity |
|------|------|----------|
