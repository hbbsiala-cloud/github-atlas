# Construction plan: the centre of gravity

Form: affaan-m/ECC `skills/blueprint`. Planner role: `.claude/agents/planner.md`. Order of repos: `docs/USE-PLAN.md`. Draft 1 was reviewed by an independent reader; this is draft 2.

Overall exit condition: a visitor can go centre, job, category, repository window, and back, by mouse and by keyboard, in light and in dark, on a wide and a narrow screen; `sh init.sh` passes; independent reviewers have scored the result.

Every step also ends with two records: the proof for each repo used in that step goes into `data/use_plan.json`, and the Built with page shows it.

| # | Step | Depends on | Uses (use-plan number) | Check | Exit condition |
|---|---|---|---|---|---|
| 1 | Owner approves `docs/design/centre-of-gravity.md` and answers its five calls | none | 4 | The owner's words in `progress.md` | Approval and answers recorded; decision record written (it replaces 0001) |
| 2 | Review the design before code; rewrite `docs/DESIGN.md` (colour, type, motion) | 1 | 7, 8, 9 | Findings answered one by one; `pipeline/contrast.py` extended to measure every ring colour against its background, light and dark | No open high finding; all measured pairs pass |
| 3 | Three variants of the first screen as still pages with real names, wide and phone; owner chooses | 2 | 10, 11, 12 | At 1200 pixels wide: every ring item at least 32 pixels to press and its name at least 12 pixels high. If one ring fails, the two-ring layout is used | Six pictures (three looks, wide and phone); choice recorded |
| 4 | Records: extend `pipeline/build.py`, which already writes one file per repository, to also write one per category and per job; write the 25 missing category descriptions; map three categories to jobs | 1 | 18 | New checks in `pipeline/verify.py`: every repository, category and job has a record; no empty category description | Checks pass |
| 5 | Build the centre and rings, no motion; the centre becomes the start page; feed, follow and notes are hidden | 3, 4 | 13, 15, 16, 17 | `sh init.sh`; keyboard walk over all 45 items; the feed link is gone from the header and the start address opens the centre | All ring items reachable and named |
| 6 | Build the window for job, category and repository | 5 | 13, 19 | Open and close by mouse, keyboard and link, in light and dark | Every window has its own link |
| 7 | Motion: circling, picking, opening | 6 | 14 | Motion review table; still rings when the device asks for less motion | No failed standard |
| 8 | Phones, by the owner's call 4 | 6 | 13 | Pictures at 400 pixels wide, light and dark | Every item pressable at 400 pixels |
| 9 | List view and Picks filter | 6 | none | `sh init.sh`; rows still filter and sort | List works as before |
| 10 | AI files from the records | 4 | 21, 22 | `pipeline/verify.py`: page and files agree, except automatically found videos | Check passes |
| 11 | Text pass over everything a visitor reads | 6 | 23 | Before and after of changed lines | Done for every visible text |
| 12 | Independent checks and fixes | 7 to 11 | 24, 25, 26, 27 | Findings in `data/reviews.json` | No open high finding; scores recorded |

Steps 2 and 3 can run beside step 4. Opinions (use-plan step 20) run before or after step 12 by the owner's call 5. The AI-readability score (use-plan step 28) is measured before step 10 and after step 12.

## Risks
- Rings with 34 items may be unreadable: step 3 has a pass rule and a named fallback.
- Most windows will be thin at first (69 of 575 have opinions): stated in the design, timing is the owner's call.
- Motion can make people unwell: it stops on focus and is off when the device asks for less motion.
- The redesign could again remove what the owner liked: nothing is deleted, and step 3 gives him the choice.
- New category colours could fail contrast: step 2 measures them.
