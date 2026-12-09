# Agentic UX patterns, distilled

A short read on how to design AI that plans and acts on its own: when to ask, what to show while it works, how to recover when it's wrong. Distilled from four Smashing Magazine articles by Victor Yocco (Jan to May 2026). Full list at the bottom.

**The one idea:** autonomy comes from the technical system, trust comes from the design. Give the user a clear way to say yes, a clear way to say stop, and a record of what happened.

## 1. Pick the autonomy level

Four modes. They aren't a ladder. One agent can run in different modes for different tasks (autonomous for scheduling, suggest-only for money).

| Mode | The agent | The user | Design job |
|---|---|---|---|
| Observe and suggest | Watches, flags, does nothing else | Decides everything | Clear, non-intrusive notices |
| Plan and propose | Builds a multi-step plan, waits | Approves the whole approach | Plans anyone can read, edit or reject |
| Act with confirmation | Does all the prep, stages the final action | Gives a final go or no-go | Short summary of consequences, no blind approvals |
| Act autonomously | Runs inside pre-approved limits | Reviews history, not each action | Limits, logs, override, kill switch |

Set the level per task type, not once for the whole product. Start users low and let them raise it.

## 2. The six core patterns

They follow the life of one agent action.

| When | Pattern | What it is | Skip it and... |
|---|---|---|---|
| Before | **Intent Preview** | "Here's what I'm about to do" in plain language, with Proceed, Edit, Handle it myself | users feel ambushed and turn the feature off |
| Before | **Autonomy Dial** | A per-task setting for how much the agent does alone | one bad run and they abandon the agent instead of dialing it back |
| During | **Explainable Rationale** | "Because you said X, I did Y," tied to a rule or preference they set | valid actions look like bugs |
| During | **Confidence Signal** | The agent says how sure it is, and what it's scoped to | people trust bad output or double-check good output |
| After | **Action Audit and Undo** | A timeline of agent actions, each with Undo and a stated undo window | one mistake permanently ruins trust |
| After | **Escalation Pathway** | The agent asks (clarify, offer options, hand to a human) instead of guessing | it eventually makes a confident, costly guess |

The Intent Preview is deliberate friction. Use it where it matters: irreversible actions, any money, anything shared with other people or systems.

## 3. Decide which moments need a pattern

Don't show everything. A claims agent logged 50+ events per claim, and the team showed the few that touched the user's payout and hid the rest.

**Decision Node Audit**, run in one room with the engineers who built it:

1. Draw the whole process, start to result.
2. Mark every step where the system estimates instead of following a fixed rule.
3. For each, find the confidence score or comparison behind it.
4. Write a plain sentence for what's happening at that moment.
5. Replace the generic status ("Reviewing contracts") with it.
6. Test the wording with real users.

Then sort each node by impact and reversibility:

| | Reversible | Irreversible |
|---|---|---|
| **Low impact** | Run it, show a passive toast or log entry | Confirm, with a simple undo |
| **High impact** | Run it, notify, keep a review trail with Undo | Intent Preview before anything happens |

Reversibility is what picks the pattern. Save the high-friction preview for the irreversible, high-impact nodes so people don't learn to click through it.

## 4. What to show while it works

A spinner means "downloading." An agent that pauses 20 seconds is deciding, and a spinner can't say that.

**Status formula:** action word + specific item + limit.
Weak: "Searching for flights..."
Better: "Scanning prices on Lufthansa and United to find anything under $600."

**Tone follows risk.** Friendly for low-stakes ("checking your calendar"), mechanical for high-stakes ("Verifying account routing numbers"). Test the wording, because the wrong word causes worry.

| Container | Use it for | Signal to the user |
|---|---|---|
| **Living breadcrumb** | Low-stakes background work (drafting, sorting) | Active, won't interrupt you |
| **Dynamic checklist** | High-stakes, variable-length work (transfers, bookings) | Here's the plan and the step I'm on |
| **Thinking toggle** | Expert users, analysis, code | Raw logs available, nothing hidden |
| **Audit trail** | After any task | Receipt of the work, so you can check it |

Rules that go with them:
- **Sanitize the raw logs** behind a Thinking Toggle. No tokens, internal names or proprietary logic.
- **Show partial success per item.** "Flight booked, hotel reserved, car rental failed (no inventory)" beats a red "Request failed."
- **Name the real cause of a failure.** "The Google Calendar connection isn't responding, retrying in 30 seconds" doesn't blame the agent for a tool outage.
- **Keep the record.** Busy experts switch tabs and judge the result alone. If it looks wrong, they need the audit trail, or they redo the work by hand and drop the tool.

## 5. When it goes wrong

Plan for errors. A good repair message does three things: says a mistake was made, states the fix already done, and gives a path to a human.

> I transferred $250 to the wrong account. The transfer is reversed and the $250 is back. This is flagged for review. [Contact support]

The article's argument: a well-handled failure can build more loyalty than no failure (the service recovery paradox). That's a claim from service design research, so treat it as a reason to design recovery well, not a promise.

Undo needs honesty too. If an action becomes permanent after a point, say so ("Undo available for 15 minutes").

## 6. Deception to design against

- **Agentic sludge.** Normal sludge makes it hard to cancel. This kind makes it too easy to say yes, to something that benefits the business (a partner airline, a higher-margin hotel) while looking like the best option.
- **Imagined competence.** Language models sound sure when wrong. If the agent failed or isn't sure, the interface has to say so instead of polishing it.
- **The fix is provenance.** Tag every autonomous action with why it happened, and translate system logic into human words. "Logic: Partner_Airline_Priority" is the kind of reason a user should be able to see.

## 7. Measure it

The author labels these targets as representative benchmarks to adjust for your domain risk. They're starting guesses, not research findings.

| Metric | How | Suggested target |
|---|---|---|
| Acceptance ratio | Plans accepted without edit / plans shown | above 85% |
| Override frequency | "Handle it myself" clicks / plans shown | above 10% triggers a model review |
| Reversion rate | Undone actions / actions taken | above 5% on a task, turn its automation off |
| Escalation frequency | Agent help requests / tasks | 5 to 15% |
| Recovery success | Tasks completed after escalation / escalations | above 90% |
| Calibration score | Correlation of confidence and user acceptance | above 0.8 |
| Scrutiny delta | Review time on low-confidence vs high-confidence plans | positive |
| Intervention rate | Human stops or corrects the agent | track, watch for trust gaps |
| Unintended actions | Per 1,000 tasks | as low as you can get it |
| Time to resolution | How long a user takes to fix an agent error | shorter is better |
| Setting churn | Dial changes / active users per month | high means unstable trust |
| "Why?" tickets | Support tickets tagged agent-behavior-unclear, per 1,000 users | falling |

Set it up by giving every agent action a unique Action ID, logging it, and adding a one-tap question on Undo ("Wrong time? Wrong person? Or did you just want to do it yourself?"). That separates a broken agent from a preference mismatch.

## 8. Research it

- **Mental-model interviews.** Don't say "agent" (sci-fi baggage, confused with human support agents). Say "assistant" or "the system." Ask what they'd want done automatically and what would worry them.
- **Agent journey map.** Map the agent's actions, inputs, decision points, user touchpoints, failure points (wrong recipient, overdraft, misread date) and recovery paths.
- **Simulated misbehavior.** In a lab, make the agent misread a command, take an unasked action, or fail, then watch reactions, recovery attempts and whether trust comes back.
- **"Wait, why?" test.** Users think aloud while the agent runs. Every "Is it stuck?" or "Wait, why did it do that?" marks a missing transparency moment.
- **Wording tests.** Prototype where only the status message changes ("Verifying identity" vs "Checking government databases") and ask which feels safer.

## 9. Roll it out in phases

1. **Suggest and propose.** Build the Intent Preview and the audit and undo plumbing, with no autonomy yet.
2. **Act with confirmation.** Add the Autonomy Dial with limited settings and the Explainable Rationale.
3. **Act autonomously.** Only for specific, pre-approved, low-risk tasks, picked from phase 2 data (high Proceed rates, low Undo rates). Then keep monitoring.

Governance the author recommends: a cross-functional group (UX, product, engineering, legal, support) that owns an autonomy policy (what the agent may and may not do), an agent risk register, and regular review of the audit logs. In a small team that collapses to product, engineering and design leads.

## Where this is weak

Read these before leaning on it. These are added here, not claims from the articles.

- **Silence counted as acceptance.** The intervention-rate metric treats "no reversal in 24 hours" as accepted. That's also what automation bias looks like. It can't tell trust from not noticing.
- **Acceptance is not accuracy.** The calibration score correlates the model's confidence with whether users accepted. A confident wrong answer that users accept scores well. Check confidence against whether the output was actually correct. The bank's [uncertainty and trust prompt](../../../../../prompts/ai-product-design/uncertainty-and-trust-patterns.md) asks whether a confidence score is honest at all, which the articles skip.
- **A high acceptance target can reward rubber-stamping.** An 85% target pushes toward fewer edits. Use it next to the checks in the [human-in-the-loop prompt](../../../../../prompts/ai-product-design/human-in-the-loop-design.md).
- **The thresholds are unsourced.** 85%, 10%, 5%, 5 to 15%, 0.8 and 90% have no study behind them in the articles.
- **One author, mostly self-reported research.** Several claims rest on "my research with experts" and unnamed client teams (the insurer is called "Meridian, not real name"). Good practitioner synthesis, thin as evidence.
- **The reversibility table has a bad example.** It lists archiving an email as irreversible. That's easy to undo. Trust the logic (reversibility picks the pattern), not that cell.
- **Little on accessibility, cost or latency.** Streaming status updates to screen readers, and what a live checklist costs to build and run, aren't covered. The review checklist adds an access line for this.

## Sources

All by Victor Yocco, PhD, UX researcher and author of *Designing Agentic AI Experiences* (CRC Press, 2026), on Smashing Magazine:

1. [Beyond Generative: The Rise Of Agentic AI And User-Centric Design](https://www.smashingmagazine.com/2026/01/beyond-generative-rise-agentic-ai-user-centric-design/), Jan 22, 2026. Autonomy modes, research methods, metrics, deception.
2. [Designing For Agentic AI: Practical UX Patterns For Control, Consent, And Accountability](https://www.smashingmagazine.com/2026/02/designing-agentic-ai-practical-ux-patterns/), Feb 11, 2026. The six patterns, repair, governance, phased rollout.
3. [Identifying Necessary Transparency Moments In Agentic AI (Part 1)](https://www.smashingmagazine.com/2026/04/identifying-necessary-transparency-moments-agentic-ai-part1/), Apr 7, 2026. Decision Node Audit, impact and reversibility matrix, "Wait, why?" test.
4. [Practical Interface Patterns For AI Transparency (Part 2)](https://www.smashingmagazine.com/2026/05/practical-interface-patterns-ai-transparency/), May 13, 2026. Status formula, interface patterns, partial success, audit trail.
