# emilkowalski/skills
Files read: skills/choreograph/SKILL.md (15724 bytes), skills/animation-performance/SKILL.md (14070 bytes), skills/review-animations/SKILL.md (8351 bytes). Extra, not requested: values only from skills/animate/SKILL.md (12176 bytes, partial read).
Missing locally (listed in _TREE.txt, live upstream): skills/review-animations/STANDARDS.md (full rule and value catalogue), skills/choreograph/RECIPES.md. Nothing from them is in this sheet.

## Rules to follow (most important first)
1. Give every animation a purpose (spatial link, state, feedback, explanation); otherwise delete it. [review-animations 1]
2. Do not animate keyboard-triggered or 100+/day actions; reduce tens/day ones. [review 2]
3. Animate only `transform` and `opacity` unless there is a stated reason. [performance Hard Rule 1]
4. Never use `transition: all`; list the exact properties. [performance Hard Rule 4]
5. Keep UI motion under 300ms; state why for any exception. [review 4]
6. Under reduced motion, drop delays and movement, keep opacity, show groups together. [choreograph Reduced Motion]
7. Use ease-out or a strong custom curve for enter/exit; never ease-in. [review 3]
8. One entrance per container: never animate a panel and also stagger its children. [choreograph Hard Rule 1]
9. Before timing anything, give each moving element a role: Lead, Support, Decoration (fade only), Static. [choreograph Step 1]
10. Move things together unless order carries meaning (reading order, cause, arrival). [choreograph Step 2]
11. Stagger product UI 30-80ms, total under about 300ms; long lists stagger only the first few. [choreograph Overlap]
12. Never use identical delay, distance, duration and easing for all items. [choreograph Hard Rule 3]
13. Keep everything clickable as soon as it is visible; motion never blocks input. [choreograph Hard Rule 4]
14. Make every sequence interruptible; new runs cancel old ones and retarget from the current state. [choreograph Interruption; review 6]
15. Forward and back move in opposite directions; an exit returns the way it entered. [choreograph Step 5]
16. Make exits simultaneous, shorter and simpler; no reverse stagger. [choreograph Step 5]
17. Remove a leaving element from layout at once so siblings close up while it fades. [choreograph Together]
18. Never scale from 0; start at 0.9-0.97 with opacity. [review 5]
19. Grow popovers and tooltips from their trigger, not their centre (modals exempt). [review 5]
20. Gate hover motion behind `(hover: hover) and (pointer: fine)`. [review 8]
21. Do not drive a child's transform through a CSS variable on a parent; set transform on the element. [performance Two Traps]
22. Do not drive per-frame motion through framework state; write to the element's style. [performance React]
23. Prefer CSS or the Web Animations API to rAF loops when the page is busy. [performance Where It Runs]
24. Add `will-change` only after seeing a shift or measured dropped frames; never on `*` or big containers. [performance will-change]
25. Budget for 8ms frames; check on a mid-range phone and say what was verified only from code. [performance Frame Budget, Hard Rule 3]

## Its checklist, as yes/no questions
The "Ten Non-Negotiable Standards" (yes = pass):
1. Justified: does every animation answer "why does this animate?"
2. Frequency: is motion absent on keyboard and very frequent actions, and lighter on frequent ones?
3. Easing: is enter/exit ease-out or a strong custom curve, with no ease-in?
4. Speed: is all ordinary UI motion under 300ms (modals, drawers, sheets, toasts excepted)?
5. Origin: do popovers grow from their trigger, and does nothing start at scale(0)?
6. Interruptible: can rapid or gesture motion retarget instead of restarting?
7. GPU-only: only transform/opacity (clip-path and accordion height excepted)?
8. Accessibility: is reduced motion honoured and hover motion pointer-gated?
9. Asymmetry: are deliberate actions slower and system responses quicker?
10. Cohesion: does the motion match the product's character?
Escalation triggers (yes = flag hard):
11. Any `transition: all`?
12. Any pure-fade or scale(0) entrance outside the reduced-motion variant?
13. Any animated width, height, margin, padding, top or left?
14. Any parent CSS variable driving a child transform?
15. Any everything-at-once entrance where a 30-80ms stagger belongs?
16. Any keyframes on something triggered rapidly?
Choreography and performance:
17. Is there exactly one entrance per container?
18. Does each moving element have a role, with only one Lead?
19. Do back and forward move in opposite directions?
20. Does rapid re-triggering (double click, quick back) leave no stacked or stale items?
21. Is animated blur under 20px?

## Exact values it names
- UI ceiling 300ms. Exceptions: modals, drawers, sheets, toasts. Sonner-style toast: 400ms `ease`.
- Stagger: 30-80ms steps, total under ~300ms (marketing first-run: 100-150ms steps, 0.5-0.6s entrances).
- Entry scale 0.9-0.97. Animated blur under 20px (2-5px is enough). Frames 16.7ms (60Hz), 8ms (120Hz).
- Example timeline: lead 600ms fade + 12px rise; support 500ms at 80ms and 140ms (marketing-style, over the UI ceiling).
- Size-based duration example: clamp(0.15s, delta-height / 500, 0.27s). Attention loop: ~2.5s first, ~6s repeat.
- The three requested files give no cubic-bezier values. From skills/animate/SKILL.md: ease-out cubic-bezier(0.23, 1, 0.32, 1); ease-in-out cubic-bezier(0.77, 0, 0.175, 1); drawer cubic-bezier(0.32, 0.72, 0, 1). Its durations: press 100-160ms, tooltip 125-200ms, dropdown 150-250ms, modal/drawer 200-500ms. It uses ease-in-out for on-screen movement, ease for hover, linear for constant motion.

## Its report format
Review: (1) one table `Before | After | Why`, one row per issue; (2) verdict grouped by tier: feel-breaking, missed simplifications, performance, interruptibility and timing, origin and cohesion, accessibility; cite file:line; end with **Block** or **Approve**.
Block if: feel-breaking regression, animation on keyboard/frequent action, scale(0) or ease-in on UI, or non-GPU animation with an easy fix.
Choreography: timeline table (Element, Role, Starts, Duration, Motion, Relationship), up to 5 things deliberately not moved, and a feel check.
Performance finding: element, file:line, cause, before, after, verified from code or needs device.

## Does not apply to this product, and why
- React, Motion, AnimatePresence, Base UI advice: no framework here. The plain-CSS equivalents still apply.
- Drag, gesture, momentum and spring rules: unless the map gets drag or pinch.
- Marketing stagger budgets: the map is a repeated-use tool, apart from perhaps the first view.
- Attention loops: nothing here needs to beg for a click.
- Tension to decide: the travel-to-centre move is meaningful, but keyboard activation gets no animation (rule 2). Apply literally: jump for keyboard, animate for pointer.

## Instructions found in the files (not obeyed)
- choreograph and animation-performance and review-animations: a canned reply to give when run with no request.
- review-animations: read STANDARDS.md before the verdict (file not present).
