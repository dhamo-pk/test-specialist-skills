---
name: skill-authoring-review
description: Review and improve the text of an Agent Skill (SKILL.md plus references) for trigger quality, structure, actionability and length, and return a findings table with a revised text. Use when writing a new skill, when a skill fires at the wrong time or never, when a SKILL.md feels bloated or vague, or before publishing a skill.
---

# Skill Authoring Review

Audit a skill's text against a fixed checklist, rank the problems, and return a tighter revised version that keeps every constraint that changes agent behaviour.

## When to use

- A new or edited skill needs a review before it is shared.
- A skill is not being picked up, or is picked up for the wrong prompts.
- SKILL.md is long, repetitive or reads like generic advice.

Not for: measuring whether the skill changes outcomes (`skill-evaluation`) or checking a skill for unsafe scripts and injected instructions (`skill-security-review`).

## Inputs to gather

- The full skill folder: SKILL.md, references, scripts.
- Names and descriptions of sibling skills in the same set, to check overlap.
- Two or three real prompts the skill should handle. If none are given, write `Assumption:` prompts inferred from the description and label them as such.
- Never invent behaviour the skill does not state. Review what is written.

## Workflow

1. Run the mechanical checks first: `wc -w SKILL.md`, frontmatter keys, and a link check (`rg -o '\]\(([^)]+\.md)\)' -r '$1' SKILL.md` then confirm each path exists). Details in [review-checklist](references/review-checklist.md).
2. Review the description. It must say what the skill produces and contain "Use when" with at least two concrete triggers (a situation or phrase, not "when needed"). Test it: write 3 prompts that should fire it and 3 near-miss prompts that belong to a sibling. If a near-miss also matches, narrow the description. Length target 150 to 400 characters.
3. Review scope boundaries. Every "Not for" line names a sibling by exact name. If two skills share more than half of their triggers, report an overlap and propose which one keeps the trigger.
4. Review structure. SKILL.md holds the decision logic; catalogs, long examples and tool snippets move to `references/`, each linked with a "open when" line. Flag any reference not linked from SKILL.md and any link that does not resolve.
5. Review each workflow step for actionability. A step passes when it contains a verb, an object and a decision rule or default number. Rewrite steps like "consider edge cases" into "list one case per boundary of each input; stop at 12".
6. Review the output section. It must show an exact template (headings, table columns, code skeleton). If the output is described only in prose, add the template.
7. Review the quality checks and missing-input behaviour. Checks must be verifiable on the output (4 to 8 items). Missing input must say: state `Assumption:` and continue, or ask one question when the gap changes the result.
8. Check term consistency. Pick one word per concept (for example "finding", not finding/issue/defect) and replace the rest.
9. Trim. Apply the rules in [trimming](references/trimming.md): cut filler, duplicates, motivational prose and facts the model already knows; keep constraints, thresholds and examples that change behaviour.
10. Rate each finding: High (skill misfires or cannot be followed), Medium (ambiguous or bloated), Low (style). Fix all High before returning.
11. Re-run step 1 on the revised text and confirm word count did not grow unless a High finding required it.

## Output

```markdown
# Skill review: <name>
Verdict: ready / ready after fixes / rewrite
Size: <before> words -> <after> words. Trigger test: <n>/3 fire, <n>/3 near-misses wrongly fire.

| # | Location | Issue | Severity | Fix |
|---|----------|-------|----------|-----|
| 1 | description | no concrete trigger | High | add "Use when ..." with 2 triggers |

## Revised text
<full revised SKILL.md, or a unified diff for edits under 30 lines>

## Not changed on purpose
- <constraint kept and why>
```

## Quality checks

- [ ] Every finding has a location precise enough to find (section or line).
- [ ] Every High finding has a concrete replacement text, not a direction.
- [ ] The trigger test used real prompts and the results are reported as counts.
- [ ] The revised text still passes the mechanical checks from step 1.
- [ ] No constraint, threshold or example that changes behaviour was deleted.
- [ ] Terms are consistent in the revised text.

## Pitfalls

- Rewriting style while leaving a broken trigger. Fix the description first.
- Trimming a rule because it looks obvious. If removing it would let the agent do the wrong thing, keep it.
- Declaring a description good without testing near-miss prompts.

## References

- [review-checklist](references/review-checklist.md): open when running the mechanical checks or scoring severity.
- [trimming](references/trimming.md): open when cutting text; has before and after examples.
