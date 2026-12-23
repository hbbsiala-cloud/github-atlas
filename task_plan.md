# Task plan (kept by following OthmanAdi/planning-with-files)

## Goal
One clear place for AI on GitHub: we are the centre, jobs and categories circle in colour, and a window shows everything related to what is picked, for people and for their AI.

## Constraints
- Use repos by running, following or copying them. "Inspired" does not count. Order: `docs/USE-PLAN.md`.
- No code before the owner approves the design.
- Only four named programs may be run, in the cloud workspace, each after a light check (`docs/SECURITY.md`).
- Social features are set aside. Nothing is deleted.
- Plain English for visitors. One change at a time; `sh init.sh` must pass.

## Phases
- [x] A. Organise the work (use-plan steps 1 to 6)
- [ ] B. Design before code (7 to 12)
- [ ] C. Build the centre and the window (13 to 19)
- [ ] D. Fill in the information (20 to 23)
- [ ] E. Check everything (24 to 29)

## Rulings (decisions I took where the owner left the choice to the work)
- Name in the centre: "Center of Gravity". Cost if wrong: one text change.
- Phones: jobs as a row, the picked job's categories under it, the ring as a picture. Cost if wrong: rebuild of the phone layout only.
- Each category is placed beside one job, spread so no job is crowded. Cost if wrong: a change of order in one function.
- Build work is on the branch `centre-of-gravity`, not on `main`, so the public site stays as it is until the first screen is verified.
- `docs/DESIGN.md` and the contrast measurements wait for the owner's choice of look, because the colour pairs depend on it.
- gstack's design tools and superpowers' workspace scripts were not used; their steps were followed by hand.

## Rulings of 23 December, night (the owner said: decide alone, respect the repos)
- The experience is travel through one sky, not windows (decision 7). Cost if wrong: the list view still works alone; the sky is two files.
- Home shows 11 jobs although diagram-design says nine at most. Mitigation: three families. Cost if wrong: add a family level (one more click).
- GitHub's design file wants capital-letter labels; hallmark forbids them. We follow hallmark.
- Buttons are 32 pixels with a mouse (agent-skills allows 24) and 44 on touch (ui-ux-pro-max asks 44 everywhere).
- Nothing clickable drifts; only a star layer turns (emilkowalski, agent-skills). The owner asked that "everything is circling"; this is the part of that wish the rules allow. Cost if wrong: one CSS rule.
- The gold centre is about 15% darker in the dark theme, after the reviewer's remark on glare. Cost if wrong: one token.
- logo-design-skill says stop for approval after three drafts; brainstorming says ask first. Both skipped on the owner's instruction to decide alone. The mark and the design stay easy to change.
- open-design's colours were not used (light-only orange, against eye comfort).
- last30days and geo-optimizer were not run: the first needs the owner's yes to a list of internet sites, the second needs the new screen to be public.
- A job's count is the sum of its own main categories, so the 11 jobs add up to 555 and the 20 unsorted repositories are separate.
- No accessibility scanner was installed: running new outside code is beyond the four programs the owner allowed.

## Next Step
The owner looks at the new first screen (pictures in `docs/evidence/screens/`, or the branch built with `sh init.sh`). Then, in order: (1) his yes or no on the sites last30days would contact; (2) publish the branch when he says so, then run geo-optimizer before and after; (3) remove the hidden feed, follow and notes code; (4) a screen-reader test by a person; (5) ECC's five-axis evaluator on the whole result.
