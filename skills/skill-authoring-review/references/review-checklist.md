# Review checklist

## Mechanical checks (run as commands)

```bash
S=path/to/skill
wc -w "$S/SKILL.md"                         # body target 450-750 words, hard cap 900
head -n 6 "$S/SKILL.md"                     # frontmatter: name, description only
rg -n '[\x{2013}\x{2014}]' "$S"             # dash characters (if the house style bans them)
rg -ni 'placeholder|lorem' "$S"            # placeholder text
rg -o '\]\(([^)#]+)\)' -r '$1' "$S/SKILL.md" | while read p; do
  [ -e "$S/$p" ] || echo "BROKEN LINK: $p"; done
ls "$S/references" | while read f; do
  rg -q "references/$f" "$S/SKILL.md" || echo "UNLINKED: $f"; done
```

## Severity guide

| Severity | Meaning | Examples |
|----------|---------|----------|
| High | Skill misfires or the agent cannot follow it | no "Use when"; description matches a sibling; broken link; step with no action; no output template |
| Medium | Ambiguous or bloated | body over 750 words; duplicated rule in two sections; undefined term; check that cannot be verified |
| Low | Style only | inconsistent capitalisation; long sentence; missing blank line |

## Description tests

1. Should-fire prompts (3): phrased the way a user types, not the way the description is worded.
2. Near-miss prompts (3): belong to the nearest sibling skill. They must not match the description's triggers.
3. Over-broad words to flag: "any", "all", "everything", "general", "help with".
4. Under-specific words to flag: "when needed", "as appropriate", "quality".

## Actionability test per workflow step

A step passes if it has: a verb, an object, and one of a decision rule, a default number, a command or a named column. Otherwise rewrite or delete.

## Progressive disclosure

- Always loaded: frontmatter. Loaded on trigger: SKILL.md. Loaded on demand: references.
- Put in SKILL.md only what every run needs. Put in references anything used by one branch of the workflow.
- Keep references one level deep: SKILL.md links to them, they do not link to further files the agent must chase.
