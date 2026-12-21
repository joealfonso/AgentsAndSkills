# Status

Last updated: 2026-12-20

## Done

- Drafted a short article on how and why to use this repo, then moved it to Obsidian, since only I read drafts: `00 Inbox/How and why to use my AgentsAndSkills repo.md` in the vault.
- Rewrote the article around the repo's goal: I save things in many places and struggle to recall them, so this is where I add, groom, audit, use and recall them over time. The README's opening now states that goal (PR #21, merged).
- Compared the repo against Jereme Evans's "Harness engineering patterns" (jereme.net, 2026-12-08). The app-architecture half (proto, contracts, command handlers, dead-letter queues) doesn't apply. The harness half mostly does, and the repo already covers checks with block/allow cases, hooks whose deny messages give the fix, regenerate-and-diff in CI, and rules that need a recorded failure and expire.
- Spec review step and stop-patching rule in `templates/CLAUDE.md` and `templates/design-CLAUDE.md` (PR #20, merged).
- CLAUDE.md size check: `scripts/check_claude_md.py` fails any CLAUDE.md, CLAUDE.local.md or AGENTS.md over 150 lines and lists how to cut it. 41 tests, in CI (PR #19, merged).
- Unbacked-rule ratchet: `harness/unbacked-baseline.json` holds the 302 existing unbacked rules. `agent_harness.py --check` fails on a new or reworded unbacked rule, and on a listed one that's gone. `--baseline` rewrites the list on purpose (PR #22, merged). From here, a new line in any agent prompt needs a control or a deliberate `--baseline` change.
- Claude Code feature reminders, PR #25, merged. `claude-code/feature-reminders.md` lists seven features (`/skill-doctor`, `/diff`, `claude plugin eval`, `@` sessions, `/fork`, `/goal`, Concise style) and when each is for, checked against the installed 2.1.296 on 2026-12-13. A short "Claude Code features" block is in `templates/user-CLAUDE.md` and already copied into the live `~/.claude/CLAUDE.md`, so any session names the right one when it fits.
- UX sources, PR #23, merged. The Design Review Card has a new `references/sources.md` with a source for each line: Nielsen's heuristics, WCAG 2.2 criteria, the HAX guidelines and PAIR. Lines with no source say "practice". The usability test plan and the UX copy pass prompts got Sources sections, and The User Who Hates This says which heuristics it means. All sources were checked against the live pages on 2026-12-10.
- DESIGN.md specifics rule: `rules/design-md-specifics.md` lists the five things a DESIGN.md needs (type with numbers, a layout per section, motion as events, real copy, specific don'ts). Listed in both READMEs, the design-guide catalog and `templates/CLAUDE.md`. Branch `ace/design-md-rules-4d6598`, PR open.

## In progress

- Nothing.

## Next

- Claude usage audit (`claude-usage-audit.md`, spend from Apr 16 to Dec 5, 2026) is in PR #27, open. Once it merges, reset local `main` to `origin/main`: local `main` still holds the original commit (`bed33b4`).
- Pick where the article gets published. If it ends up linked from the README or the site, bring the final version back into this repo.
- An empty `articles/` folder is left in the `repo-usage-article` worktree (the guardrails hook blocked removing it). Git ignores it, so it can go when the worktree is cleaned up.

## Open questions

- The usability test plan numbers severity 1 = blocks, 4 = cosmetic. That's the reverse of Nielsen's scale. Flip it to match, or keep it?
- ISO 9241-11:2018 (the definition of usability) isn't cited. iso.org refused the fetch (403), so I haven't checked its title or definition.
- The "buttons say what will happen" copy rule still has no primary source.
- `tools/design-review-card.html` has no sources. Link it to the new file?

- Should `/start` copy the size check into the repos it sets up?
- `scripts/README.md` says `test_guard.py` has 61 cases. It has 117. Fix, or generate the count in `build.py`?
- A second-model review (the article's cross-company reviewer) through the gemini MCP, which failed to connect on 2026-12-09.
- This repo has no CLAUDE.md of its own with the verify commands (the five CI steps).
- Should game-team's art-director check DESIGN.md against design-md-specifics when it drafts one? Its list (vision, palette, shapes, shading, HUD, do/don't, banned looks, intake checklist) overlaps on don'ts only.
