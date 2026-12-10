# <Project name>

<One sentence: what this is, who it's for, and the decision this work feeds. Keep this whole file under ~150 lines; past that, instructions start getting ignored.>

<!--
For design and research projects with no code. A coding repo uses templates/CLAUDE.md instead.
What goes where (delete this comment once the file is filled in):
- Hard rules are hooks (the guardrails plugin), and rules about me live in ~/.claude/CLAUDE.md. Neither goes here.
- This file holds what only this project knows: where things live, the review path, what stays out of git.
- Notes and research only I read go in Obsidian. This repo holds what gets shared or built on.
- If you copied this by hand instead of running /start, add the raw research folder to .gitignore.
-->

## Where things live

<Delete any line the project won't use, and change the paths if the repo already keeps these somewhere else. Folders get made when their first file goes in.>

- `brief.md`: the problem, who has it, what's known versus assumed, and what success looks like. Draft it with the Problem Framing Brief.
- `research/`: plans, guides, field notes and synthesis. Participants are P1, P2 and so on.
- `research/raw/`: recordings, transcripts, the key that maps IDs to people, and anything else with names or contact details. Gitignored.
- `design/`: flows, specs, blueprints, and links to the Figma files.
- `reviews/`: one file per review, ending with its verdict line, or with the follow-up list for a Design Review Card (it has no verdict).
- `decisions.md`: the decision log, newest first.

## How to work here

<The routing assumes the "Design or research work" kit: design-guide, design-review, prompt-library and review-personas.>

- Not sure what's next: ask design-guide. It works out where the work is and runs the right resource. If the work is earlier than the ask (a critique with no brief), say so before doing what was asked.
- Brief before design. If `brief.md` doesn't yet name the problem, the users and the success measure, say so and ask before you spec or critique screens.
- Findings cite evidence: a participant ID and session, or a source. A finding with nothing behind it is an assumption, so label it as one.
- Whoever made something doesn't sign it off. If this session made it, run the review in a review-as persona subagent or a fresh session, and say which.
  - Any design before handoff: the Design Review Card.
  - A feature that uses AI: the AI Design Rubric. High-consequence AI or a launch gate: the AI Readiness Review.
  - Second opinions through review-as: the strict senior product designer for craft, the user who hates this for the emotional read, the burned-out engineer for whether it can be built, the typographer for type.
  - Save each review in `reviews/`. Work isn't done until its flags are fixed or written up in `decisions.md` as accepted.
  - If a second review flags the same area again, stop patching screens. Go back to the brief or the flow, find what the flags have in common, and tell me before the next round.
- Any decision that closes off an option goes in `decisions.md`: date, the decision, why, the evidence, and what it gave up.
- A coded prototype gets its own repo, set up with `/start` as a web app, so this repo stays the design record.

## Boundaries

<Only what no hook enforces.>

- Never: commit anything from `research/raw/`, or write a participant's name or contact details anywhere outside it.
- Ask first: changing the success measure in `brief.md`, sharing anything outside the team, and sending anything from `research/` through a connector, upload or web tool (Figma, Notion, Slack, a transcription service). Reading it in this session is fine.
- Deleting participant data for consent or retention is done by hand. guardrails turns deletes into moves to `_archive/`, so the data would still be on disk.
- <Client or NDA limits, if any.>

## Project notes

<Stakeholders, deadlines, the Figma file, where the research lives if not here. Keep it short.>
