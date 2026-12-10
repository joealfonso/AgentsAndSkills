# Scripts

| Script | What it does |
|---|---|
| [build.py](build.py) | Syncs `personas/` and `prompts/` into their plugins, generates the review-persona subagents, and rebuilds every index and generated README. Run after adding or editing a persona or prompt. `--check` fails without writing if anything is out of date. |
| [skills.sh](skills.sh) | Draws skills and agents out of the repo without the plugin system: `list`, `link <name>\|all` (symlinks into `~/.claude`), `unlink`, and `zip <name>` for uploading to claude.ai. |
| [check_links.py](check_links.py) | Fails if any relative Markdown link points at a missing file. |
| [agent_harness.py](agent_harness.py) | The agent harness in [harness/](../harness): `--check` (static, plus the ratchet against `harness/unbacked-baseline.json`), `--baseline` (rewrite that list on purpose), `--garden` (real usage, expired controls, unbacked rules), `--eval` and `--smoke` (model runs), `--prune`. |
| [test_agent_harness.py](test_agent_harness.py) | Block and allow cases for the agent hook, plus tests for rule cutting, control checks and expiry. |
| [test_guard.py](test_guard.py) | 61 cases for the guardrails hook: what it should deny, ask about and allow, including the archive suggestions and delete exceptions. |
| [check_claude_md.py](check_claude_md.py) | Fails if any `CLAUDE.md`, `CLAUDE.local.md`, `.claude/CLAUDE.md` or `AGENTS.md` is over 150 lines (`--max-lines N` to change it), and says what to move out. Comment lines count. Stdlib only, so another repo can copy it as is. |
| [test_check_claude_md.py](test_check_claude_md.py) | Cases for the size check: the limit, each file name, the skipped folders, `--max-lines`, the fix-it message, and the bank's own templates. |

CI ([`.github/workflows/check.yml`](../.github/workflows/check.yml)) runs `build.py --check`, `check_links.py`, `test_guard.py`, `test_agent_harness.py`, `agent_harness.py --check`, `test_check_claude_md.py` and `check_claude_md.py` on every push, plus JSON and plugin validation.
