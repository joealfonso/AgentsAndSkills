# Status

Last updated: 2026-12-09

## Done

- Drafted a short article on how and why to use this repo, then moved it to Obsidian, since only I read drafts: `00 Inbox/How and why to use my AgentsAndSkills repo.md` in the vault.
- Rewrote the article around the repo's goal: I save things in many places and struggle to recall them, so this is where I add, groom, audit, use and recall them over time. The README's opening now states that goal (PR #21, merged).
- Compared the repo against Jereme Evans's "Harness engineering patterns" (jereme.net, 2026-12-08). The app-architecture half (proto, contracts, command handlers, dead-letter queues) doesn't apply. The harness half mostly does, and the repo already covers checks with block/allow cases, hooks whose deny messages give the fix, regenerate-and-diff in CI, and rules that need a recorded failure and expire.
- Spec review step and stop-patching rule in `templates/CLAUDE.md` and `templates/design-CLAUDE.md` (PR #20, merged).
- CLAUDE.md size check: `scripts/check_claude_md.py` fails any CLAUDE.md, CLAUDE.local.md or AGENTS.md over 150 lines and lists how to cut it. 41 tests, in CI (PR #19, merged).
- Unbacked-rule ratchet: `harness/unbacked-baseline.json` holds the 302 existing unbacked rules. `agent_harness.py --check` fails on a new or reworded unbacked rule, and on a listed one that's gone. `--baseline` rewrites the list on purpose (PR #22, merged). From here, a new line in any agent prompt needs a control or a deliberate `--baseline` change.

## In progress

- Nothing.

## Next

- Pick where the article gets published. If it ends up linked from the README or the site, bring the final version back into this repo.
- An empty `articles/` folder is left in the `repo-usage-article` worktree (the guardrails hook blocked removing it). Git ignores it, so it can go when the worktree is cleaned up.

## Open questions

- Should `/start` copy the size check into the repos it sets up?
- `scripts/README.md` says `test_guard.py` has 61 cases. It has 117. Fix, or generate the count in `build.py`?
- A second-model review (the article's cross-company reviewer) through the gemini MCP, which failed to connect on 2026-12-09.
- This repo has no CLAUDE.md of its own with the verify commands (the five CI steps).
