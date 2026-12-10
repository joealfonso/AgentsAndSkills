# Sources

Where each line of the Design Review Card comes from. Checked against the pages on 2026-12-10. Lines marked "practice" are common review practice with no single primary source behind them.

## By line

| Line | Source |
|---|---|
| p1, p2, p3 | Practice |
| s1 Empty | [Kaplan 2021], [Nielsen H1] |
| s2 Loading | [Nielsen H1] |
| s3 Error | [Nielsen H9], [Neusesser & Sunwall 2023] |
| s4 Partial, s5 Full, s6 First time | Practice |
| e1 Long strings, e5 Small screen and large text | [WCAG 2.2] 1.4.4 Resize Text (AA), 1.4.10 Reflow (AA) |
| e2, e3, e4 | Practice |
| a1 Keyboard | [WCAG 2.2] 2.1.1 Keyboard (A), 2.4.3 Focus Order (A) |
| a2 Screen reader | [WCAG 2.2] 4.1.2 Name, Role, Value (A) |
| a3 Contrast | [WCAG 2.2] 1.4.3 Contrast (Minimum) (AA), 1.4.11 Non-text Contrast (AA) |
| a4 Not color, position or shape alone | [WCAG 2.2] 1.4.1 Use of Color (A), 1.3.3 Sensory Characteristics (A) |
| a5 Targets and motion | [WCAG 2.2] 2.5.8 Target Size (Minimum) (AA). Reduced motion is 2.3.3 Animation from Interactions, which is AAA, so it goes past an AA target. |
| w1 Labels in user words | [Nielsen H2] |
| w2 Errors say what to do | [Nielsen H9], [Neusesser & Sunwall 2023] |
| w3 No overpromising | [HAX] G1, G2 |
| r1 Undo, edit, back out | [Nielsen H3] |
| r2 Destructive actions marked | [Nielsen H5], [HAX] G16 for AI features |
| r3, r4 | Practice |
| ai1 AI is visible | [HAX] G1, [AI Act Art. 50] |
| ai2 Why this result | [HAX] G11 |
| ai3 Can say "I'm not sure" | [HAX] G2, G10 |
| ai4 Override or reverse | [HAX] G8, G9 |
| ai5 Path for confident wrong answers | [PAIR] Errors + Graceful Failure, [HAX] G9 |

## References

- **[Nielsen H1–H10]** Nielsen, J. (1994, last reviewed 2024). *10 Usability Heuristics for User Interface Design*. Nielsen Norman Group. H1 Visibility of System Status, H2 Match Between the System and the Real World, H3 User Control and Freedom, H5 Error Prevention, H9 Help Users Recognize, Diagnose, and Recover from Errors. https://www.nngroup.com/articles/ten-usability-heuristics/
- **[Neusesser & Sunwall 2023]** Neusesser, T. & Sunwall, E. (2023). *Error-Message Guidelines*. Nielsen Norman Group. https://www.nngroup.com/articles/error-message-guidelines/
- **[Kaplan 2021]** Kaplan, K. (2021). *Designing Empty States in Complex Applications: 3 Guidelines*. Nielsen Norman Group. https://www.nngroup.com/articles/empty-state-interface-design/
- **[WCAG 2.2]** W3C (2023, republished 12 December 2024). *Web Content Accessibility Guidelines 2.2*. W3C Recommendation. https://www.w3.org/TR/WCAG22/
- **[HAX]** Amershi, S. et al. (2019). *Guidelines for Human-AI Interaction*. CHI '19. G1 Make clear what the system can do, G2 Make clear how well the system can do what it can do, G8 Support efficient dismissal, G9 Support efficient correction, G10 Scope services when in doubt, G11 Make clear why the system did what it did, G16 Convey the consequences of user actions. https://www.microsoft.com/en-us/haxtoolkit/library/
- **[PAIR]** Google People + AI Research. *People + AI Guidebook*, chapter Errors + Graceful Failure. https://pair.withgoogle.com/guidebook-v2/
- **[AI Act Art. 50]** Regulation (EU) 2024/1689, Article 50. See the AI Readiness Review's [sources](../../ai-readiness-review/references/sources.md) for the full citation.
