# UI: space by grouping, never evenly

Paste into a front-end project's CLAUDE.md.

```markdown
## Spacing

Space shows what belongs together. A heading or label sits close to the content it introduces, and the gap before the next group is clearly larger.

- Gap between groups is at least 2x the gap between a label and its content. If they look equal, it's wrong.
- Label-to-content gap is small: about 0.25-0.5em, or one step on the spacing scale.
- Put the space on the group, not on each element: margin above a section, little or none under its heading.
- Section labels align with their content. A label set off to the side of its items (an inline "Guide" next to a stacked block) reads as a separate thing.
- Use spacing tokens (`--space-xs` ... `--space-xl`) and name them by role: `--gap-label`, `--gap-item`, `--gap-section`.
- When reviewing a screen, squint: every heading should visibly attach to the block below it, not float between two blocks.
```

**Why:** on the ai-evaluation-book site, the nav's section labels ("Read in order", "Playbooks by situation", "Reference") sat the same distance from their links as from the section above. Every row got equal space, so the groups didn't read as groups. It keeps happening.
