# Claude Code usage audit (Apr 16 to Dec 5, 2026)

**Source:** every Claude Code transcript on this Mac (`~/.claude/projects`, 1,165 files, 231 main sessions, 928 subagent runs, 71,224 API calls, de-duplicated by message ID). Claude.ai chat and Cowork sessions are not included.

**Pricing:** current Anthropic list API rates, applied to all history. Cache writes at 1.25x input (5 min) and 2x (1 hour). Thinking tokens are billed as output and are included. If you're on a subscription, this is what the same work would cost on the API, not what you paid.

| Model | $ in / out / cache read per MTok |
|---|---|
| Fable 5.2 | 8 / 40 / 0.20 |
| Opus 5.5 | 4 / 20 / 0.20 |
| Sonnet 5.5 | 2 / 10 / 0.10 |
| Sonnet 5 | 2 / 10 / 0.20 |
| Sonnet 4.6 | 3 / 15 / 0.30 |
| Haiku 5.5 | 0.10 / 0.50 / 0.01 |

## Headline

**Total API-equivalent cost: $7,834.** 62% of it ($4,900) was spent in November.

### What the money paid for

| Component | Cost | Share |
|---|---|---|
| Re-reading cached context (cache reads) | $3,422 | 44% |
| Writing context into cache (cache writes) | $3,054 | 39% |
| Output and thinking | $1,357 | 17% |
| Uncached input | $1 | 0% |

**The main finding:** 83% of the spend went to re-sending context, and only 17% went to the model thinking and writing. The average call carried **260k tokens of context**. The cost comes from how big the sessions and subagent runs grow and how long they live. Reasoning depth is a small part of it.

### By model

| Model | Cost | Share | Calls |
|---|---|---|---|
| Opus 5.5 | $6,122 | 78% | 55,821 |
| Fable 5.2 | $1,000 | 13% | 3,522 |
| Sonnet 5.5 | $447 | 6% | 8,813 |
| Sonnet 5 | $199 | 3% | 1,771 |
| Sonnet 4.6 | $66 | 1% | 1,243 |
| Haiku 5.5 | $0.13 | 0% | 54 |

### Main thread vs subagents

| | Cost | Share |
|---|---|---|
| Subagents | $4,499 | 57% |
| Main sessions | $3,335 | 43% |

Opus 5.5 subagents alone cost $3,861 (49% of the total).

### By project (top 5)

| Project | Cost | Share |
|---|---|---|
| FootballGame | $3,141 | 40% |
| RustbucketRoyale | $1,436 | 18% |
| HorseRacingGame | $660 | 8% |
| MusicSite | $496 | 6% |
| Sailinggame (incl. worktree) | $664 | 8% |

### By context size per call

| Context | Calls | Cost |
|---|---|---|
| under 100k | 10,363 | $698 |
| 100k to 200k | 27,183 | $1,998 |
| 200k to 400k | 27,907 | $2,920 |
| 400k to 700k | 10,940 | $2,021 |
| over 700k | 3,841 | $1,022 |

Calls above 400k context are 21% of calls but 39% of the cost.

## Where the waste is

1. **Coming back to a big session after a break.** The cache expires after 5 minutes (or after an hour on 1-hour writes). When it expires, the whole context gets rewritten at 1.25x to 2x instead of read at 0.05x. I found **933 full-context rebuilds after an idle gap**, costing **$1,734 more** than cache reads would have. That's 22% of all spend, and it buys nothing.
2. **Sessions that never end.** The top sessions ran 95 to 285 hours with 200 to 320 messages each and hit 960k context. 28 sessions went past 500k. Cache reads above 150k context cost **$1,660**.
3. **Opus does all the subagent work.** The dev-team, game-team and web-team agents have no `model:` line (I checked the AgentsAndSkills copies), so each one runs on whatever the main thread uses. test-writer, a11y-auditor, tech-writer, playtester and general-purpose search all ran on Opus 5.5, and some ran on Fable 5.2.
4. **general-purpose is used for search.** It was spawned 390 times ($2,159). The cheaper, read-only Explore agent was used 3 times.
5. **Subagent context grows fast.** Subagents start small (median 13k), but over their runs they average 250k. They made 39,557 Bash calls, and Bash output across all sessions came to 142M characters (about 35M tokens), which then gets re-read on every later turn.
6. **Whole-file reads.** 383 Read results were over 40k characters. 1,699 of 7,849 reads (22%) re-read a file already read earlier in the same transcript.
7. **Screenshots.** 7,759 images went into context, mostly browser-pane screenshots for game and site checks. Each one stays in context and is billed again on every later call.
8. **Fable 5.2 costs twice as much as Opus 5.5.** It cost $1,000. Some whole sessions ran on Fable (HorseRacingGame $228, RandomGame $66), including routine turns.
9. **Every change gets the full team.** The engineer, code-reviewer and test-writer chain (CLAUDE.md: engineer never reviews its own work) ran 94/98/69 times. Each agent rebuilds its own view of the codebase. That's worth it for real features but expensive for small changes.
10. **Working from the parent folder.** Sessions run from `~/Documents/GitHub` itself cost $256 and averaged 318k context (one Sonnet 5 session averaged 441k). Working from a project folder keeps the context to that project.

**What's not a problem:** output and thinking are only 17% of spend. Corrections ("no", "still broken") showed up in only 35 of 3,770 messages, and you interrupted only 21 times. Your prompting is fine. The cost is structural.

## Top 10 improvements (ranked by estimated savings)

Savings are estimates over this 8-month window and partly overlap. Taken together, I estimate **$2,500 to $3,500 less (30% to 45%) with the same quality of output**.

1. **Start a fresh session (or `/compact`) when you come back from a break of more than about 10 minutes.** Leave a short handoff note in the repo, such as a `NOTES.md` or a commit message. A fresh 30k-token start costs much less than rewriting 400k. *Est. $1,200 to $1,700.*
2. **One task per session, and `/clear` once a feature is merged.** This matches your one-feature-per-worktree rule. Try to keep the main thread under about 200k. When the context meter passes that, compact or hand off. *Est. $1,000 to $1,600.*
3. **Pin subagent models in the agent frontmatter.** Set `model: sonnet` for test-writer, a11y-auditor, tech-writer, playtester, artist and spec-writer. Leave engineer, code-reviewer and debugger on inherit (Opus) for quality. Sonnet 5.5 costs half as much as Opus 5.5 on every token type. *Est. $500 to $900.*
4. **Use `Explore` (or a `model: sonnet` scout) for searching and reading.** Save general-purpose for work that needs judgment. *Est. $400 to $800.*
5. **Keep Opus 5.5 as the default and switch to Fable 5.2 only for a specific hard problem.** That could be a gnarly physics or AI bug, or a design decision Opus got wrong twice. Switch back after it's solved. Don't start sessions on Fable. *Est. about $500.*
6. **Scale the review chain to the size of the diff.** For a full feature, keep engineer, reviewer and tester. For a change under about 50 lines, or a copy or tuning tweak, use one Sonnet reviewer and no new test-writer. You could add this as a size rule to the dev-team CLAUDE.md. *Est. $200 to $400.*
7. **Trim tool output before it enters context.** Have agents run tests and builds in quiet mode and pipe them through `tail -50` or `grep -E "FAIL|Error"`. Add a line about this to each project's CLAUDE.md. This affects both main threads and subagents. *Est. $200 to $400.*
8. **Read files in targeted pieces.** Use Grep to find the spot, then Read with offset/limit. Split game files over about 1,000 lines, since each re-read of a large file is billed again at every later turn. *Est. $100 to $300.*
9. **Use text instead of screenshots for checks.** Use `read_page`, `get_page_text` or `javascript_tool` to check state, and take screenshots at `scale: 0.5` only when the visual itself is what you're judging. Hand visual QA to a short-lived playtester subagent so the images never enter your main thread. *Est. $100 to $300.*
10. **Leave reasoning effort alone on the main thread and lower it on mechanical subagents.** Output and thinking are only 17% of spend, so cutting effort where you do your real work saves little and risks quality. Add `effort: low` to tech-writer and a11y-auditor style agents, where the work is checklist-shaped. *Est. under $100. This is a quality safeguard more than a saving.*

## Method notes

- Cache rebuild = one call whose cache write was over 30k tokens and over half its context. I classified each rebuild by the gap since the previous call in the same transcript.
- Session-level figures for forked or resumed sessions can overlap, because a forked transcript repeats its parent's history. The totals above are de-duplicated.
- Subagent `model:` settings come from the AgentsAndSkills repo copies. The installed plugin cache may differ.
