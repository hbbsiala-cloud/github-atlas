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

## Next Step
The owner chooses one of the three looks in `docs/design/variants/` (or asks for changes). Then: answer the second design review, rewrite `docs/DESIGN.md` for the chosen look, and start plan step 4 (records).
