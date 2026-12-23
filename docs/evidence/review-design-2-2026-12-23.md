# Second review of the centre-of-gravity design (23 December 2026)

Reviewer: a separate reader that did not write the design, following google/elephant-goldfish-model's review stages 6 (comprehension), 7 (design critic and structure) and 9 (implementation readiness). Stages 5 and 8 and its fix loops were skipped, and it ran in one context, which the method itself rates as weaker. It read the draft before the owner's answers were written into it.

Verdict: ready with fixes; settle the three high items before plan step 5.

| # | Severity | Finding | Checked by me | Answer |
|---|---|---|---|---|
| 1 | High | The document did not carry the approved answers; the phone layout existed only in pictures, without search or list, and the fourth job ran off the screen | True of the draft it read; status and answers were written in the same hour | Phones section added; phone pictures now show search, List and a fading edge on the job row |
| 2 | High | No placement rule; the pictures said "the job it serves most" but the generator picked the least crowded job (Design and media sat with Social media manager) | True: the generator balanced, it did not rank | Every category now has one main job, written by hand in `data/jobs.json` (`main`), stated in the design, for the owner to check |
| 3 | High | The pass rule measured width only; on a laptop 700 pixels high the names shrink to about 7 pixels; widths 401 to 1199 undefined | True: 13 x 720 / 1240 = 7.5 | Three layouts by width and height; laptop pictures drawn at 1280 by 720 |
| 4 | Medium | Motion: rigid or not, upside-down names, no pause on touch | True | Rings turn as one piece, pause button, names flip |
| 5 | Medium | Windows hide the lit-up rings; no close button; replace or stack undefined | True | Side panel when wide, close button, one window at a time |
| 6 | Medium | Text on category colours unchecked; the generator's contrast choice used a wrong constant | Partly: the constant was wrong (0.0189, correct 0.0649 for ink luminance 0.0149). With the correct choice 4 of 34 colours fall below 4.5 to 1 (lowest 4.12), not 26. Background failures confirmed: 8 on night, 2 on white, 4 on pale | Constant corrected; no text on the four colours; shades adjusted after the look is chosen, then checked on every run |

Not checked by the reviewer: the counts 69, 27 and 72 (outside its reading list).
