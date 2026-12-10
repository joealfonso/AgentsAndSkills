---
title: "UX copy pass"
category: design-work
use_when: "screens are designed but the words are placeholder, internal or vague"
inputs: "the UI text, context on users and the flow"
---

# UX copy pass

**Use when:** screens are designed but the words are placeholder, internal or vague

**You'll need:** the UI text, context on users and the flow

## Prompt

```text
Do a copy pass on this UI.

Context: [who uses it, what they're trying to do, tone of the product]
Strings (label each with where it appears):
[PASTE]

For each string that needs work: the original, a rewrite, and the reason in a few words. Principles:
- Buttons say what will happen ("Send invoice", not "Submit").
- Errors say what went wrong and what to do next, without blame.
- Internal or system names become user words.
- Nothing promises more than the product does, especially AI features.
- Shortest version that's still clear.

Leave good strings alone and don't list them.
```

## Sources

- Errors say what went wrong and what to do: Nielsen's heuristic 9, Help Users Recognize, Diagnose, and Recover from Errors, in [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) (1994, last reviewed 2024), and Neusesser, T. & Sunwall, E. (2023), [Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/).
- Internal names become user words: heuristic 2, Match Between the System and the Real World.
- Shortest clear version: heuristic 8, Aesthetic and Minimalist Design.
- AI features don't overpromise: Amershi et al. (2019), [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/haxtoolkit/library/), G1 and G2.
- Buttons say what will happen: common UX writing practice. I haven't found a primary source for it yet.
