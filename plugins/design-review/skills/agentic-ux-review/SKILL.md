---
name: agentic-ux-review
description: Review an agentic AI feature (one that plans and takes multi-step actions, not just generates text) for control, consent, transparency and recovery. Picks the autonomy level, maps decision moments to the right pattern (intent preview, autonomy dial, rationale, confidence, audit and undo, escalation), checks status copy and failure handling, and returns a follow-up list. Use for "review this agent flow", "does the agent ask before acting", "what should the agent show while it works", "design the agent's progress states", "autonomy levels", "how should the agent recover from a mistake".
---

# Agentic UX Review

A pass over a design where an AI agent acts on the user's behalf: books, sends, moves, deletes, buys, files. It checks that the user can say yes, say stop, see what's happening, and recover from a mistake. The output is a follow-up list, like the Design Review Card, plus a pattern map.

The full distillation of the source articles (patterns, status copy rules, metrics, research methods, and where the articles are weak) is in `references/agentic-ux-patterns.md`. Read it before reviewing. This file is the procedure.

## Which review to use

- **Is it agentic?** If the AI only generates or recommends and a person does every action, use `ai-design-rubric` instead. This skill is for agents that plan and act across steps, run in the background, or touch other systems.
- **Weight.** Run `design-review-card` first if the basics (states, edges, access) aren't covered. Run this for the agent-specific questions. For high-consequence features or a launch gate, finish with `ai-readiness-review`.
- **Overlap.** The rubric's agency criteria (a1 to a3) and transparency criteria (t1 to t3) ask whether these things exist. This skill asks which pattern fits each moment and whether it's built right.

## How to run it

1. Get the material: screens, flow, spec, or a description of what the agent does. Note what you were given in the header.
2. List the agent's actions. For each, write the impact (low or high) and whether it can be undone. If the material doesn't say, that's a "?" and the first follow-up.
3. Name the autonomy level for each task type: observe and suggest, plan and propose, act with confirmation, or act autonomously. One level for the whole product is itself a finding.
4. Walk every line below and mark it:
   - **✓ Looks good**: you can point to where the material handles it.
   - **? Open question**: it's not handled, or you can't tell. Write the actual question.
   - **– Not reviewed**: the material doesn't cover this area.
5. Fill the pattern map, then the follow-up list.

Mark generously and don't invent problems. A "?" is a question, not an accusation.

## The checklist

**01 Autonomy.** Who is allowed to do what alone.
- a1. Autonomy is set per task type, not once for everything.
- a2. New users start low and can raise it, and lower it after a bad run without abandoning the agent.
- a3. Anything autonomous has written limits, an override, and a kill switch.
- a4. High-stakes actions (money, legal, personal data, access, employment) never run without confirmation.

**02 Before it acts.** Consent.
- b1. Irreversible, financial or shared actions show an intent preview first.
- b2. The preview is plain language ("Cancel flight AA123"), not system terms ("cancel_booking(4A7B)").
- b3. It offers three paths: proceed, edit the plan, handle it myself.
- b4. Low-impact, reversible actions don't get the same preview, so people don't learn to click through.

**03 While it works.** Transparency.
- c1. Status messages name the action, the item and the limit ("Scanning Lufthansa and United prices for anything under $600"), not "Working" or "Loading".
- c2. The status is tied to a real decision moment, not a loop animation.
- c3. High-stakes, variable-length work shows a checklist of steps with the current one marked.
- c4. Low-stakes background work uses a quiet indicator, not a modal.
- c5. Tone matches risk: friendly for small things, exact for money and data.
- c6. If raw logs are offered, they're sanitized (no tokens, internal names, proprietary logic).

**04 Why, and how sure.**
- d1. Each autonomous action carries a short reason tied to the user's own rule or preference ("Because you pre-approved same-day rebooking").
- d2. Confidence is shown only if it's honest. If the scores aren't calibrated, use sources, agreement or abstaining. See `prompts/ai-product-design/uncertainty-and-trust-patterns.md`.
- d3. The agent states what it covers and what it doesn't.
- d4. Recommendations don't quietly favor the business (partner airline, higher-margin option) without saying so.
- d5. When the agent failed or isn't sure, the interface says that. It doesn't sound confident to cover it.

**05 After, and when it goes wrong.**
- e1. Every agent action is in a timeline with a status (done, in progress, undone) and a persistent record someone can find later.
- e2. Every reversible action has Undo, and a time-limited one says how long it lasts.
- e3. Partial success shows per item (what worked, what didn't), not a single failure banner.
- e4. A failure points to the real cause. A broken connection doesn't read as the agent being incompetent.
- e5. An error message acknowledges the mistake, states the fix already done, and links to a human.
- e6. When intent is unclear, the agent asks (clarify, options, or hand to a person) instead of guessing.
- e7. A user who looked away can still find out what happened and why, from the audit trail.

**06 Access.** The articles don't cover this, so check it.
- f1. Status changes reach screen reader users (live regions, not just animation), without flooding them.
- f2. The preview, checklist and undo work by keyboard alone.
- f3. Nothing about progress or confidence is carried by color or motion alone.

**07 Measurement and ownership.**
- g1. Every agent action has an ID that persists in logs.
- g2. Undo asks one short question: wrong time, wrong person, or "I wanted to do it myself."
- g3. Someone owns the autonomy policy and the list of ways the agent can fail.
- g4. Autonomy expands in phases, driven by data (proceed rate, undo rate), not by the roadmap.
- g5. It's been tested with real users: mental-model interviews, a "wait, why?" session, and a simulated agent mistake.

## Output

Header: what was reviewed, and what the agent does in one line.

**Pattern map.** One row per agent action:

| Action | Impact | Reversible | Autonomy level | Pattern it needs | In the design? |
|---|---|---|---|---|---|

Pattern choices: irreversible and high-impact gets an intent preview. High-impact and reversible gets notify plus audit and undo. Low-impact and reversible runs with a log. Reversibility picks the pattern.

**Follow-up list.** Every "?" as a real question, most consequential first, tagged with its line number (b1, e3). Don't write "needs better transparency". Write "what does the user see between 'Uploading' and the final payout, and which of the agent's three estimates can they inspect?"

**Weakest assumption.** One line on the assumption the design leans on hardest and has no evidence for (for example, that silence means acceptance, or that users will read the preview).

**Next.** Name the one next step: a research method from the reference doc, `human-in-the-loop-design` for review volume, `ai-failure-modes` for the failure list, or `ai-readiness-review` when 3 or more items in sections 01, 02 or 05 are open.

## Keep in mind

- Don't treat the article metric targets (85% acceptance, 5% reversion, and so on) as findings. They're the author's starting guesses. Suggest instrumenting first, picking thresholds from the product's own risk.
- A high acceptance rate on previews can mean rubber-stamping. Pair it with `human-in-the-loop-design`.
- Silence after an autonomous action isn't proof of trust.
