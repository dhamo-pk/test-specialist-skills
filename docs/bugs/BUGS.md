# Ask and bug log

One row per ask, in the user's words. A row closes only with proof.

| # | Date | Ask (user's words) | Status | Proof |
|---|------|--------------------|--------|-------|
| 1 | 2026-12-17 | "create a git repo" | done locally | repo on branch `feat/initial-skills`, not yet committed |
| 2 | 2026-12-17 | "translate to en" | done (as original English) | 39 skills, validator: 0 non-English lines |
| 3 | 2026-12-17 | "find the faults there and fix it" | done | faults turned into rules in docs/skill-style-guide.md, enforced by scripts/validate_skills.py (0 problems) |
| 4 | 2026-12-17 | "create new version of skills" | done locally | 39 skills in skills/, not yet committed |
| 5 | 2026-12-17 | "no reference to this repo pls" | done | validator blocklist passes; 0 shared 8-word phrases with the source |
| 6 | 2026-12-17 | "original skills, curated set" (chosen option) | done locally | see rows 4 and 5 |
| 7 | 2026-12-18 | "add mit" | done locally | LICENSE (MIT), README License section |
| 8 | 2026-12-18 | "skill engineering - add" | done locally | 3 skills, validator 42/0 problems, 0 shared phrases with source |
| 9 | 2026-12-18 | "can you install the skill so i can use it" | done | 42 symlinks in ~/.claude/skills; 39 already listed as available in this session |
| 10 | 2026-12-18 | "link for gh pls" | done | https://github.com/dhamo-pk/test-specialist-skills (private), branch feat/initial-skills, commit cbd9bbe |
| 11 | 2026-12-18 | "if the names are wong for ex skill names, name it to appropriate" | done locally | renamed regression-selection to regression-test-selection, requirement-to-test to requirements-to-tests; validator 42/0; links repointed |
| 12 | 2026-12-18 | "apppend to prev commit" | done | amended into the first commit, force-with-lease pushed to feat/initial-skills |
| 13 | 2026-12-18 | "pr and merge it" | done | PR #1 squash-merged to main as 7fbf983 |
| 14 | 2026-12-18 | "i made it public" (info) | noted | |
| 15 | 2026-12-18 | "possible to add a github actions to auto update the skills on it sonw?" | partial | user chose weekly Claude PRs + Mac sync. Mac sync installed and ran (exit 0). Workflow linted and step logic tested; needs OPENROUTER_API_KEY secret and merge before first real run |
| 16 | 2026-12-18 | "lets use any free fom open router" | partial | workflow uses free OpenRouter models via scripts/improve_skills.py, 32 tests pass; first live run needs OPENROUTER_API_KEY secret |
| 17 | 2026-12-18 | "yes" (merge PR #2 + manual run once key is set) | done | PR #2 merged as 249a8be; run 50185938884 succeeded and opened PR #3 |
| 18 | 2026-12-18 | Bug (found in first run): empty model reply crashed a skill instead of trying the next model | fixed, PR #4 merged (14ef067) | test_empty_content_falls_through_to_next_model; live recheck pending |
| 19 | 2026-12-18 | Bug: repo-relative paths from the model were rejected, but its summary still claimed the edits in the PR | fixed, PR #4 merged (14ef067) | tests for path normalization and dropped claims; live recheck pending |
| 20 | 2026-12-18 | Bug: model deleted markdown table separator rows; validator did not catch it (PR #3) | fixed, PR #4 merged (14ef067) | new validator rule; it also found and fixed 78 header-only tables in 32 existing skills |
| 21 | 2026-12-18 | "check if pr 4 ran with new model if all ok thne yes" | done | PR #4 run used nemotron via OpenRouter; merged |
| 22 | 2026-12-18 | "research and all, compliance skill , gdpr , soc, iso, eu mainly.." | done, PR #5 merged (560b2f4) | 7 skills, web-researched; AI Act dates rechecked by me; validator 51/0 |
| 23 | 2026-12-18 | "research about ux skill to finetune beatufy the ux ui .-you can take refe frm my dhamo ux qa skill" | done, PR #5 merged (560b2f4) | ui-visual-polish, ux-flow-review; WCAG 2.5.8 and CWV figures rechecked at w3.org and web.dev; TS scripts pass tsc --strict |
| 24 | 2026-12-18 | "once done, pr pls" | done | PR #5 merged (560b2f4) |
| 25 | 2026-12-18 | "yes, install ad merge" | done | PR #4 and #5 merged, PR #3 closed, sync ran: 51 skills linked at 560b2f4 |
| 26 | 2026-12-18 | Bug: run 50187812765 was cancelled at the 30 min job limit; free models took 12+ min per request and the script had no time budget | fixed in branch fix/improve-skills-time-budget | 42 tests pass; live run 50194547885 finished in 33 min and opened PR #8 |
| 27 | 2026-12-18 | "Create skill for" (pasted 12-section local business website checklist) | done, PR #7 | local-business-website-qa: 169 checks (all 12 sections, 7 added, 2 pairs merged); read-only checks run live against example.com |
| 28 | 2026-12-18 | "merge ordeer - as per you.." | done | merged #6 (1ba2f8c), #8 rebuilt to its 1 skill edit (da2675e), then #7; Mac sync run after |
| 29 | 2026-12-18 | Follow-up from run 50194547885: glm never answered and a prose reply skipped a skill | fixed in branch fix/improve-skills-model-order | nemotron first; a reply with no JSON now tries the next model; 44 tests pass |
| 30 | 2026-12-19 | "can you check against all my test specialist skill in gh and local? and fix it until we get full mark on skillcheck" | done, PR #10 merged (03e3579) | all 52 skills 108/109 PASS (was 15 FAIL); only finding left is gerund naming, kept by user decision |
| 31 | 2026-12-19 | Bug (found by skillcheck): 14 descriptions are unquoted and contain ": ", which is invalid YAML; validate_skills.py splits on ":" and misses it | fixed | validator now rejects unquoted ': ' or ' #'; 3 new tests; 14 descriptions quoted; PR #10 merged (03e3579) |
