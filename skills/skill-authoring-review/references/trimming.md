# Trimming rules

## Cut

| Type | Example | Action |
|------|---------|--------|
| Filler | "It is important to carefully ensure that..." | delete the sentence |
| Duplicate | same rule in Workflow and Pitfalls | keep in the place the agent reads when it acts |
| Motivation | "Testing is crucial for quality." | delete |
| Known to the model | "A unit test checks a small unit of code." | delete |
| Hedging stacks | "you may want to perhaps consider" | state the rule or drop it |

## Keep

- Thresholds and defaults ("stop at 12", "re-run 20 times").
- Decision rules ("if over 40% are High, raise the bar").
- Output templates and column names.
- Examples that show a wrong and a right version.
- Constraints about what never to do, with the reason in a few words.

## Before and after

Before (58 words):
> It is very important that you carefully review the description of the skill to make sure that it is good. A good description is one that helps the agent decide when to use the skill, and it should include what the skill does as well as when it should be used, so that the right skill is chosen.

After (24 words):
> Description must state what the skill produces and include "Use when" with 2 or more concrete triggers. Test with 3 should-fire and 3 near-miss prompts.

Before:
> 3. Think about whether the steps are clear.

After:
> 3. For each step, confirm it has a verb, an object and a decision rule or default. Rewrite any that do not.

## Moving instead of cutting

If text is correct but used by one branch only, move it to `references/<topic>.md` and add a one-line "open when" link. Count words again: the goal is a SKILL.md the agent can read in one pass.
