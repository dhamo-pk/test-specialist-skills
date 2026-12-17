# Skill style guide

Every skill in `skills/` follows these rules. `scripts/validate_skills.py` checks the ones marked (checked).

## Layout

```
skills/<skill-name>/
  SKILL.md              required, the entry point
  references/<topic>.md optional, detail loaded only when SKILL.md says so
```

- Folder name is lowercase kebab-case and equals the `name` in the frontmatter. (checked)
- No other folders. No empty placeholder files.

## Frontmatter (checked)

```yaml
---
name: risk-based-testing
description: Prioritise testing by likelihood and impact of failure. Use when scope is larger than the time available, when planning a release, or when asked what to test first.
---
```

- Only `name` and `description`. No version, author, source URL or license fields.
- `description` is 80 to 600 characters, says what the skill does, and contains "Use when" with concrete triggers.

## Body

Sections, in this order (checked: the four required headings exist):

1. `# <Title>` and one or two sentences on the outcome.
2. `## When to use` - concrete situations. Add `Not for:` naming the sibling skill to use instead.
3. `## Inputs to gather` - what to ask for or look up. Say what to do when an input is missing (state the assumption and continue).
4. `## Workflow` - numbered steps. Each step is an action with a decision rule, not advice like "be thorough".
5. `## Output` - the exact deliverable shape: headings, a table with named columns, or a code skeleton.
6. `## Quality checks` - a short checklist the agent runs on its own output before returning it.
7. Optional `## Pitfalls` - real mistakes with the fix.
8. Optional `## References` - links to `references/*.md`, each with one line on when to open it.

## Writing rules

- English only. No other scripts or mixed-language lines. (checked)
- No em dashes or en dashes. Use a hyphen, comma, colon or full stop. (checked)
- SKILL.md body at most 900 words; move detail into `references/`. (checked)
- Every relative link resolves to a file in the repo. (checked)
- No placeholder text: `TODO`, `TBD`, `lorem`, "Need help with". (checked)
- No links or mentions of where an idea was first seen. Skills stand on their own. (checked against a blocklist)
- Concrete over generic: name the tool, the command, the column, the threshold. When a number is a judgment call, say so and give the default.
- Never invent facts about the user's system (endpoints, fields, environments). Mark assumptions as `Assumption:`.
- Tool examples are short and runnable. Prefer current defaults: Playwright for browser E2E, k6 for load, pytest / Vitest for unit, Pact for consumer-driven contracts.
