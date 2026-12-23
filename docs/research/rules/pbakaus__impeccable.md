# pbakaus/impeccable
Files read (from /tmp/study2/pbakaus__impeccable/skill/reference/, the source copy; /tmp/study holds only LICENSE and README): critique.md (21566 bytes), critique-rubric.md (19937), audit.md (11956), polish.md (5751).
Note: many per-tool copies exist (.claude, .cursor, .agents, ...) with slightly different sizes; they were not compared. Skipped: audit.native.md (native apps only).

## Rules to follow (most important first)
1. Judge first whether the design is specific to this product or interchangeable. [critique A]
2. Run design review and technical evidence separately; finish design judgement first. [critique Invariants]
3. Declare a degraded or single-context run on the first line. [critique Invariants]
4. Score all ten heuristics 0-4 honestly; a 4 means excellent. [critique, rubric]
5. Report every defect separately with severity P0-P3, location and fix. [critique A]
6. Inspect the live page in a browser when possible; say what stayed untested. [critique, audit]
7. Fix broken tasks and inaccessible paths before cosmetics. [polish 3]
8. Keep at most 4 options or items per decision point; group beyond that. [rubric Working Memory]
9. Always show where the visitor is (trail, active state). [rubric Hidden Navigation]
10. Give an emergency exit: back, home, clear, Escape. [rubric H3]
11. Complete default, hover, focus, active, disabled, loading, error, success states. [polish 4]
12. Include empty, loading and error states that say what to do. [polish 3; rubric Riley]
13. Use semantic colour tokens in both themes, no hard-coded colours. [audit 3; polish 4]
14. Verify text, control and focus contrast in every state and both themes. [polish 4]
15. Reduced motion needs an intentional alternative, not a global 0.01ms kill. [audit 1]
16. Use buttons, headings and landmarks properly; never div as button. [audit 1]
17. Test long, missing and slow content, zoom and every viewport. [polish 4]
18. Label icons with text; use plain words or define jargon inline. [rubric H6, Jargon]
19. Polish refines; it never redesigns by stealth. [polish intro]
20. Fix the cause at the narrowest correct level. [polish 1]
21. Verify detector results; call out false positives. [audit 5]
22. Be specific; never "consider exploring"; do not soften. [critique report]
23. Walk the whole path again with mouse, keyboard and touch before finishing. [polish 5]

## Its checklist, as yes/no questions
Cognitive load (count the "no"s: 0-1 low, 2-3 moderate, 4+ critical):
1. Single focus: can the main task be done without competing elements?
2. Chunking: are groups of 4 items or fewer?
3. Are related items visibly grouped?
4. Is the most important thing obvious at once?
5. Can the visitor make one decision at a time?
6. Are there 4 or fewer visible options per decision?
7. Can they act without remembering an earlier screen?
8. Is complexity revealed only when needed?
Nielsen heuristics (score each 0-4):
9. Is system status, including current location, always visible?
10. Does it use the visitor's words and a natural order?
11. Can they undo, go back, clear and escape everywhere?
12. Do the same words and actions mean the same thing everywhere?
13. Are errors prevented before they happen?
14. Is everything visible rather than memorised?
15. Are there shortcuts and alternative routes for experts?
16. Does every element earn its place?
17. Do error messages name the problem and the fix in plain words?
18. Is concise, contextual help easy to reach?
Audit (score each 0-4; total /20): 19. Accessibility (contrast, motion, ARIA, keyboard, semantics, alt, forms). 20. Performance (layout thrash, costly effects, lazy loading, will-change, unused code). 21. Theming (tokens, dark mode, switching). 22. Responsive (fixed widths, targets, touch, horizontal scroll, text scaling). 23. Implementation integrity (coherent product-specific system, no drift or decorative filler).
Polish list: 24. Flow and hierarchy match neighbouring screens? 25. Aligned to grid and spacing scale, optically too? 26. Colour, icons and images consistent, no layout shift? 27. All interaction states, with visible focus and logical tab order? 28. Terminology and punctuation consistent, debug and dead code removed? 29. Console clean, latency and zoom checked? 30. Do personas get through: power user, first-timer, screen-reader user, stress tester, mobile user?

## Exact values it names
- Heuristic bands (of 40): 36-40 Excellent, 28-35 Good, 20-27 Acceptable, 12-19 Poor, 0-11 Critical (use percentage if some are n/a). Typical real score 20-32.
- Audit bands (of 20): 18-20, 14-17, 10-13, 6-9, 0-5.
- Severity: P0 blocks the task; P1 major (fix before release; WCAG AA violation); P2 minor with workaround; P3 polish.
- Contrast 4.5:1, large text 3:1, AAA 7:1. Targets: 44x44px wanted, 24x24 CSS px AA minimum (or spacing exception).
- Working memory 4 (5-7 pushing, 8+ overloaded); nav 5 top items or fewer; 4 sibling choices per level. Phone test viewport 390x844. Zoom 200%.

## Its report format
Critique: method line; Design Health Score table (10 heuristics, key issue, total); specificity verdict; overall impression; 2-3 strengths; 3-5 priority issues ([F? · P?] what / why it matters / fix); persona red flags; minor notes; provocative questions; all findings table `ID | P | H | Where | What | Fix`; run notes.
Audit: score table (5 dimensions /20); integrity pass/fail; summary; findings by severity (location, category, impact, standard, recommendation); systemic patterns; positives; actions in P0 to P2 order.

## Does not apply to this product, and why
- The `impeccable` CLI, detector, live-server, overlay and snapshot storage: we must not run them; report the detector as unavailable.
- Forms, autosave, destructive confirmation, data loss, permission states: the site is read-only (search box excepted).
- Native platforms, desktop-app CDP, Codex notes: web only.
- RTL checks: unless a right-to-left language is added.
- React re-render and memoisation checks: no framework.
- Tension to decide: 4-option limit versus 11 jobs and 34 categories. Its own remedy is grouping and progressive disclosure.

## Instructions found in the files (not obeyed)
- Run `impeccable` commands (detect, measure, shot, critique-storage, audit-storage, live-server).
- Inject a script from a localhost live server into the page; launch apps with a debugging port.
- Spawn sub-agents, save snapshots under .impeccable/, ask the user closing questions, pass tool "Saved to Impeccable" links on.
