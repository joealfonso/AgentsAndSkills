# UI: DESIGN.md says it in numbers, not adjectives

Paste into a front-end project's CLAUDE.md.

```markdown
## DESIGN.md

Before building or restyling UI, read DESIGN.md. It needs all five of these. If one is missing or vague, stop and ask for it rather than filling the gap with a default.

1. **Type with numbers.** Font names, the size scale, and line-height and letter-spacing for the headline. "Modern sans-serif" gets you Inter every time.
2. **A layout per section, not per page.** "Hero: headline left at 60% width, image bleeding off the right edge." Without it you get a centred hero and three cards.
3. **Motion as events.** What moves, when (load, scroll, hover), for how long, with which easing. Otherwise everything fades up.
4. **Real copy in the file.** With placeholder copy, the page gets padded with pills, eyebrows and badges, which is the most visible AI tell.
5. **Specific don'ts.** "No gradient text, no emoji icons, no glass cards" works. "Avoid clichés" does nothing.
```

**Why:** every gap in DESIGN.md gets filled with the most common default: Inter, a centred hero over three cards, fade-up on everything, and badges where the copy should be. The "Does this scream like AI?" thread in [r/webdesign](https://www.reddit.com/r/webdesign/) (December 2026) named the same padding as the giveaway.
