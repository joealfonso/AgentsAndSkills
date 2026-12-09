# design-review

Four review frameworks. Three go from fast to formal, and one covers AI that acts on its own. The interactive versions of the first three are in [tools](../../tools/) and live at [josephalfonso.com/AgentsAndSkills/tools](https://josephalfonso.com/AgentsAndSkills/tools/).

| Skill | Use for | Output |
|---|---|---|
| [design-review-card](skills/design-review-card/SKILL.md) | Any design before build, 10-15 minutes | A follow-up list, no grade |
| [ai-design-rubric](skills/ai-design-rubric/SKILL.md) | AI features | Gut-check, 18 scored criteria with gates, a ship verdict |
| [ai-readiness-review](skills/ai-readiness-review/SKILL.md) | High-consequence AI features, launch gates | Risk tier, 27 evidence-backed criteria, Ready / Conditional / Not ready / Blocked |
| [agentic-ux-review](skills/agentic-ux-review/SKILL.md) | AI agents that plan and act across steps | Pattern map, a follow-up list across autonomy, consent, transparency and recovery, and the one weakest assumption |

The card suggests the readiness review when 3 or more of its AI questions come back open. AIRR's full criteria and regulatory sources are in `skills/ai-readiness-review/references/`. The agentic review's one-read summary of the source articles, with where they're weak, is in `skills/agentic-ux-review/references/agentic-ux-patterns.md`.
