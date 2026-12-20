# Agents and Skills

My bank of AI skills, personas, agents and working rules. I save useful things in a lot of places and struggle to find the right one when I need it. This is the one place where, over time, I add them, groom them, audit them, use them, and recall them when they're relevant. Everything here is plain Markdown, so it works in Claude Code, Claude Desktop/Cowork, claude.ai, or pasted into any other assistant.

## Start here: just ask

You don't need to browse this repo. There are two front doors, and you can install both:

- **Design, research or career work:** `design-guide`. Describe what you need and it picks the resource.
- **Setting up a repo, coding or design:** `bank-guide`, then `/start` in the repo. See [starting a project](#claude-code-starting-a-project).

For design work, install `design-guide` and describe what you need the way you'd ask a colleague:

```
/plugin marketplace add joealfonso/AgentsAndSkills
/plugin install design-guide@joseph-alfonso
```

> "We've been asked to add AI summaries to the dashboard. Where do I start?"
>
> "Is this spec ready for engineering?" *(spec attached)*
>
> "I have 12 interview transcripts and a readout on Friday."

The guide works out where you are in the work, names the one thing that's missing, and runs the right prompt, review, persona or template from the bank. It often catches that the work is earlier than the ask, like a critique request that's really a framing problem. On claude.ai or Claude Desktop, clone this repo, run `scripts/skills.sh zip design-guide`, and upload the zip it puts in `dist/` as a skill. Everything below is what it draws on.

## What's in here

| Folder | What it is | How to use it |
|---|---|---|
| [`plugins/`](plugins) | Skills and subagents, packaged as Claude Code plugins | Install a plugin, link a skill, or zip one for claude.ai |
| [`personas/`](personas) | 21 critique and rehearsal personas, one file each | Paste one into any chat, or use the `review-as` skill |
| [`rules/`](rules) | Reusable CLAUDE.md snippets learned the hard way | Copy the block into a project's CLAUDE.md |
| [`claude-code/`](claude-code) | Notes and patterns for running Claude Code, what keeps its prompt cache intact, and how my setup compares | Read before changing hooks, memory or workflow, or building an agent on the API |
| [`templates/`](templates) | CLAUDE.md starters for coding and design repos, notes on writing specs, a service blueprint, and a rainbow spreadsheet for usability studies | Copy into a new project or doc |
| [`prompts/`](prompts) | 82 career prompts across 14 areas, plus a context block about me | Fill in the brackets and paste, or use the `prompt-library` skill |
| [`examples/`](examples) | Sample outputs from a review skill and a persona, on two made-up specs | See what you get before installing anything |
| [`tools/`](tools) | Interactive HTML versions of the design review frameworks | Use them live at [josephalfonso.com/AgentsAndSkills/tools](https://josephalfonso.com/AgentsAndSkills/tools/), or browse the whole bank by stage: [STAGES.md](STAGES.md) |

## Catalog

To find things by where you are in the work instead of by file type, see [STAGES.md](STAGES.md).

### Skills

| Skill | Plugin | What it does |
|---|---|---|
| [design-guide](plugins/design-guide/skills/design-guide/SKILL.md) | design-guide | Start here: describe what you need, get a diagnosis, and the right resource is run for you |
| [write-like-joseph](plugins/writing/skills/write-like-joseph/SKILL.md) | writing | Writes and edits in my voice: staged drafting, banned phrases, learns from my edits |
| [review-as](plugins/review-personas/skills/review-as/SKILL.md) | review-personas | Runs any persona below as a one-shot review or a live rehearsal |
| [design-review-card](plugins/design-review/skills/design-review-card/SKILL.md) | design-review | 10-15 minute pre-build pass, 26 checks plus an optional AI check, outputs a follow-up list |
| [ai-design-rubric](plugins/design-review/skills/ai-design-rubric/SKILL.md) | design-review | Gut-check plus 18 scored criteria across six pillars, with gates and a ship verdict |
| [ai-readiness-review](plugins/design-review/skills/ai-readiness-review/SKILL.md) | design-review | AIRR-1.0: risk tiers, 27 evidence-backed criteria mapped to NIST, EU AI Act, HAX, PAIR, ISO 42001, WCAG |
| [agentic-ux-review](plugins/design-review/skills/agentic-ux-review/SKILL.md) | design-review | For AI agents that act on their own: autonomy level per task, which pattern each decision needs, status copy, recovery. Includes a [one-read summary](plugins/design-review/skills/agentic-ux-review/references/agentic-ux-patterns.md) of four Smashing Magazine articles and where they're weak |
| [job-listing-digest](plugins/job-search/skills/job-listing-digest/SKILL.md) | job-search | Daily list of new, verified-open design jobs from LinkedIn (Seattle + remote) |
| [application-tracker-update](plugins/job-search/skills/application-tracker-update/SKILL.md) | job-search | Reads Gmail for application activity and updates the tracker spreadsheet |
| [interview-prep](plugins/job-search/skills/interview-prep/SKILL.md) | job-search | Finds interviews in the next 48 hours and writes a brief for each |
| [resume-cover-letter-tailoring](plugins/job-search/skills/resume-cover-letter-tailoring/SKILL.md) | job-search | Tailors my resume and drafts a cover letter for one posting, as .docx |
| [morning-briefing](plugins/daily-ops/skills/morning-briefing/SKILL.md) | daily-ops | Today's calendar plus the unread email that needs attention |
| [kb-curator](plugins/daily-ops/skills/kb-curator/SKILL.md) | daily-ops | Weekly cleanup of the personal knowledge base: duplicates, tags, stale items |

The three design-review skills go from light to heavy: the card for any design, the rubric for AI features, AIRR for high-consequence AI features or a launch gate. The card points to AIRR when 3 or more of its AI questions come back open. The agentic review sits beside them for agents that plan and act across steps, and has no browser version yet. Interactive versions of the other three are live at [josephalfonso.com/AgentsAndSkills/tools](https://josephalfonso.com/AgentsAndSkills/tools/).

The job-search and daily-ops skills are my personal setup, published as examples to adapt. They expect Gmail, Google Calendar, Chrome or my knowledge base MCP (not in this repo) to be connected, and they're written for my search (Seattle and remote design roles, my file paths). Each has a **Config** section at the top with the values to change.

### Personas

Every persona has stop conditions (when to say nothing) and a fixed verdict line, so it reviews what's actually there instead of inventing problems. [examples/](examples) shows the same persona flagging an incomplete spec and passing a complete one. **Review** personas do one pass and return a verdict. **Rehearsal** personas stay in character for a practice conversation. Review personas also ship as Claude Code subagents.

| Persona | Mode | Use for |
|---|---|---|
| **Design critique** | | |
| [Strict Senior Product Designer](personas/design-critique/strict-senior-product-designer.md) | review | Case studies, portfolio decks, design rationale |
| [Skeptical Hiring Manager](personas/design-critique/skeptical-hiring-manager.md) | review | Resume review, portfolio walkthroughs, interview answers |
| [Junior Designer You're Mentoring](personas/design-critique/junior-designer-youre-mentoring.md) | rehearsal | Checking you can teach a concept, not just do it |
| [Enterprise Stakeholder (Non-Design)](personas/design-critique/enterprise-stakeholder-non-design.md) | review | Translating design decisions into business language |
| [Research-First Partner](personas/design-critique/research-first-partner.md) | rehearsal | Problem framing before any UI |
| [AI/ML Product Specialist](personas/design-critique/ai-ml-product-specialist.md) | review | AI features beyond the happy path |
| [Typographer](personas/design-critique/typographer.md) | review | Type in print and on screen, held to WCAG, Bringhurst and platform guides |
| **Stakeholder and leadership** | | |
| [Skeptical VP / Exec Sponsor](personas/stakeholder-leadership/skeptical-vp-exec-sponsor.md) | rehearsal | Roadmap defense, exec decks |
| [Cross-functional Eng Lead](personas/stakeholder-leadership/cross-functional-eng-lead.md) | review | Pressure-testing a spec before engineering |
| [Finance / Ops Stakeholder](personas/stakeholder-leadership/finance-ops-stakeholder.md) | review | Cost and risk framing |
| [Skip-Level Manager](personas/stakeholder-leadership/skip-level-manager.md) | rehearsal | Upward communication |
| [The New Manager You're Coaching](personas/stakeholder-leadership/the-new-manager-youre-coaching.md) | rehearsal | Coaching instead of solving |
| [Board-Level Narrative Partner](personas/stakeholder-leadership/board-level-narrative-partner.md) | review | A quarter of work in three slides |
| **Interviewing** | | |
| [Skeptical Recruiter (Screen-stage)](personas/interviewing/skeptical-recruiter-screen-stage.md) | rehearsal | Phone screen practice |
| [Competing Candidate](personas/interviewing/competing-candidate.md) | rehearsal | Finding real differentiators |
| [Compensation Negotiator](personas/interviewing/compensation-negotiator.md) | rehearsal | Holding a number under pushback |
| **Reality checks** | | |
| [The Burned-Out Engineer](personas/reality-checks/the-burned-out-engineer.md) | review | Does the spec survive implementation |
| [The User Who Hates This](personas/reality-checks/the-user-who-hates-this.md) | review | The emotional read heuristics miss |
| [Your Own Portfolio Reviewer, Six Months Later](personas/reality-checks/your-own-portfolio-reviewer-six-months-later.md) | review | Decisions made for speed, not quality |
| [The Silent Skeptic](personas/reality-checks/the-silent-skeptic.md) | review | Where a presentation loses people |
| [Calibration Committee](personas/reality-checks/calibration-committee.md) | review | Self-reviews and promotion cases, claim by claim against the level |

### Prompt library

82 paste-ready prompts for recurring career work, indexed in [prompts/README.md](prompts/README.md):

| Area | Prompts | Examples |
|---|---|---|
| Job search | 8 | Job posting decoder, resume bullet rewrite, referral ask |
| Interviewing | 7 | Story bank builder, portfolio presentation script, mock interview |
| Offers and negotiation | 4 | Offer comparison, counter-offer script, resignation plan |
| Portfolio and case studies | 6 | Case study from raw notes, NDA-safe rewrite, impact metric finder |
| User research | 9 | Research plan, usability test plan, rainbow spreadsheet, synthesis, anomaly review |
| Design work | 10 | Problem framing brief, service blueprints, edge case sweep, accessibility review |
| AI product design | 6 | AI failure modes, eval plan, human-in-the-loop design |
| Stakeholders and leadership | 8 | Exec summary, decision memo, difficult conversation prep |
| Mentoring and teaching | 5 | Feedback on junior work, workshop outline, learning plan |
| Writing and visibility | 6 | LinkedIn post, talk proposal, claim checker |
| Career growth | 6 | Brag doc entry, promotion case, first 90 days |
| Building with AI | 5 | Brief to SPEC.md, CLAUDE.md draft, subagent brief |
| Claude Projects | 1 | Visual inspiration assistant |

Paste [prompts/about-me.md](prompts/about-me.md) above any prompt so the assistant knows my background and how I want answers. The `prompt-library` skill does that and fills in the brackets for you.

### Rules

| Rule | When to add it |
|---|---|
| [git-branch-workflow](rules/git-branch-workflow.md) | `main` deploys to production |
| [responsive-overlap-check](rules/responsive-overlap-check.md) | Any front-end project |
| [spacing-by-grouping](rules/spacing-by-grouping.md) | Any front-end project |
| [design-md-specifics](rules/design-md-specifics.md) | Any front-end project with a DESIGN.md |
| [model-by-task](rules/model-by-task.md) | Projects that use subagents |
| [kill-by-pid](rules/kill-by-pid.md) | Projects with dev servers |
| [remove-unreliable-features](rules/remove-unreliable-features.md) | Data-driven products |
| [archive-dont-delete](rules/archive-dont-delete.md) | Losing a file would hurt |
| [stable-prompt-prefix](rules/stable-prompt-prefix.md) | Projects that call the Claude API |

Three of these are enforced by the `guardrails` plugin instead, since a rule in CLAUDE.md can be forgotten and a hook can't. If guardrails is on, don't paste those three into CLAUDE.md. It blocks pattern and bulk process kills (`pkill`, `killall`, `pgrep | kill`, `xargs kill`, `kill -1`), blocks deletes and replies with the `mv` into `_archive/` to run instead, blocks git commands that throw away uncommitted work (`git clean`, `reset --hard`, `checkout -- .`, `restore`, `stash drop`), and asks you to confirm any `git push` that would update `main` or `master` (including a bare `git push` while on `main`). It also checks inside `bash -c` and `eval`. It reads command text, so it catches mistakes, not a determined workaround; the [plugin README](plugins/guardrails/README.md#guardrails) lists what gets through.

## Using it

### Claude Code: install as plugins

```
/plugin marketplace add joealfonso/AgentsAndSkills
/plugin install review-personas@joseph-alfonso
```

Plugins: `design-guide` (start here for design work), `bank-guide` (start here to set up a repo), `writing`, `review-personas`, `design-review`, `prompt-library`, `dev-team`, `game-team`, `web-team`, `ai-team`, `job-search`, `daily-ops`, `guardrails`. Install only what a machine needs. `/plugin marketplace update joseph-alfonso` pulls new changes. When you change a plugin, bump the `version` in its `plugin.json`, or machines that already installed it may keep the cached copy.

### Claude Code: starting a project

Each kind of rule lives where it can't be skipped:

| Layer | Holds | Why there |
|---|---|---|
| Hooks (`guardrails`, user level) | Hard rules: kill by PID, archive instead of delete, confirm pushes to main | A hook runs every time, in every repo, set up or not |
| `~/.claude/CLAUDE.md` ([template](templates/user-CLAUDE.md)) | Rules about me: voice, sourcing, no invented metrics | Loads in every session without being copied into each repo |
| The repo's CLAUDE.md ([coding](templates/CLAUDE.md) or [design](templates/design-CLAUDE.md) template) | Routing (who makes the work, who reviews it) and project facts | Loads every session in that repo. Short, so it gets followed |
| The repo's `.claude/settings.json` | The plugin kit | Committed, so cloud sessions get the same agents and hooks |

Install these once per machine, at user level:

```
/plugin marketplace add joealfonso/AgentsAndSkills
/plugin install bank-guide@joseph-alfonso
/plugin install design-guide@joseph-alfonso
/plugin install guardrails@joseph-alfonso
/plugin install writing@joseph-alfonso
```

Then copy [templates/user-CLAUDE.md](templates/user-CLAUDE.md) to `~/.claude/CLAUDE.md`.

With both guides at user level you never need to know where something lives. Ask in your own words, in any repo: "which agent checks accessibility?" goes to `bank-guide`, and "there's a prompt somewhere for asking for a referral" goes to `design-guide`.

In a repo, run `/start` or just say what you're building. It picks a kit from [the catalog](plugins/bank-guide/skills/bank-guide/catalog.md), writes the `enabledPlugins` into that repo's `.claude/settings.json` (with `.env` files blocked from reads), adds the "How to work here" routing to CLAUDE.md (new or existing), fills in the `.gitignore` basics, and commits it all on a branch. A design or research repo gets the "Design or research work" kit and [templates/design-CLAUDE.md](templates/design-CLAUDE.md) instead: where the brief, research and decision log live, which review runs before handoff, and `research/raw/` kept out of git. It works the same on a brand-new repo and an old one, so there's no separate template repo to keep in sync. To change what a kit contains, edit `PROJECT_KITS` in `scripts/build.py`.

### Claude Code: link straight from this checkout

Symlinks mean edits in the repo are live immediately.

```bash
scripts/skills.sh list
scripts/skills.sh link write-like-joseph
scripts/skills.sh link all
scripts/skills.sh unlink all
```

### claude.ai and Claude Desktop

Zip a skill and upload it in Settings > Capabilities > Skills:

```bash
scripts/skills.sh zip review-as
```

The zip lands in `dist/`. For a scheduled task in Cowork, point the task at the skill or paste the SKILL.md body as its prompt.

### Anywhere else

Open a persona or prompt file, copy the instruction or prompt block, and paste it into a new conversation with your material.

## Adding to the bank

- **New persona:** add `personas/<set>/<name>.md` with the same frontmatter as the others (`name`, `title`, `set`, `mode`, `use_for`), then run `python3 scripts/build.py`. That makes a subagent if it's review mode and updates the skill indexes and the design guide's catalog. The `review-as` skill reads `personas/` through a symlink, so there's no copy to update. Add a row to the table above.
- **New skill:** add `plugins/<plugin>/skills/<name>/SKILL.md` with `name` and `description` frontmatter. A new plugin also needs `.claude-plugin/plugin.json` and an entry in [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).
- **New rule:** add `rules/<name>.md` with the paste-ready block and a one-line why.

Every push runs [CI](.github/workflows/check.yml): generated agents and indexes up to date, the plugin symlinks in place, no broken links, the guardrail hook tests, valid JSON, and `claude plugin validate` on the marketplace and every plugin. To run the same checks locally:

```bash
python3 scripts/build.py --check
python3 scripts/check_links.py
python3 scripts/test_guard.py
```

## License

Written content (personas, skills, prompts, rules, templates, the review frameworks) is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use and adapt it freely with credit. Scripts and hook code are MIT. Details in [LICENSE](LICENSE).
