# Claude Code features to reach for

Seven Claude Code features I want to use more, with the moment each one is for. The short version of the "when" column is in `~/.claude/CLAUDE.md` ([template](../templates/user-CLAUDE.md)), so Claude names the feature in any session when the moment comes up.

Checked against the installed Claude Code 2.1.296 on 2026-12-13: each command name and description below is in that build. `/goal` is behind a feature flag there, so it may not show in every session.

| Feature | What it does | Reach for it when |
|---|---|---|
| `/skill-doctor` | Shows how much context each skill takes and how often it's used | Sessions feel heavy, the skill list has grown, or a skill seems never to fire. Cut or merge what costs a lot and runs rarely |
| `/diff` | In fullscreen, toggles a live panel of uncommitted changes next to the chat. Inline, shows uncommitted changes and per-turn diffs | I want to watch edits land instead of reading them afterwards, or check what a turn changed |
| `claude plugin eval` | Runs a plugin's eval cases (`evals/`) and, by default, a no-plugin baseline, and reports the score difference | Building or changing a plugin in `plugins/`, or deciding whether one earns its place. Only run it on plugins I trust |
| `@` a session | Type `@` in the prompt and pick another Claude session by name, so this session can message it | Another session already found something this one needs, and I'd otherwise retell it |
| `/fork [prompt]` | Copies the conversation into a new background session and keeps working here | A side task comes up that needs this session's context but shouldn't block it |
| `/goal <condition>` | Sets a condition Claude checks before stopping, and keeps working across turns until it's met. `/goal clear` removes it | A task has a clear, checkable done state (tests pass, CI green, every file converted) and keeps stopping early |
| Concise output style | Leads with the result, skips preamble and narration | Replies are long and I'm skimming. Set it once per session, or as the default |

## Overlap with what I already do

- `/skill-doctor` and the Concise style are the tools for the token-efficiency checks I asked for in memory: heavy sessions and long output were two of the main costs in the 2026-12-05 audit.
- `/fork` and `@` mentions cover some of what separate worktree sessions do. If a fork will edit code on a different feature, it still needs its own worktree and branch, per the one-feature-one-worktree rule.
- `claude plugin eval` is the plugin-level version of `agent_harness.py --eval` in [harness/](../harness/): compare against a baseline, keep what helps.
