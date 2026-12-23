# What was done with every repository

State on 23 December 2026, late evening. One row per step of `docs/USE-PLAN.md`, in its order. "Used" means Run, Follow or Copy with proof; anything less is said. The plan has 29 steps and 28 repositories (ECC appears twice).

Summary: 18 used, 7 used in part, 1 followed without proof, 1 read and not used, 2 not run yet.

## 1. affaan-m/ECC
- **Result:** Used
- **Version and licence:** 88e768f5, MIT
- **What was done:** Its scorecard was run (15 of 39, then 22 of 39) and six of its role files were copied. In this session two of those roles (code-reviewer, a11y-architect) did the independent reviews.
- **Where to see it:** `.claude/agents/`, `docs/evidence/ecc-harness-audit-*.txt`, the two review files of 23 December (night)
- **Not done, or limits:** Its full installer was not applied (77 file operations were too many to read). Its five-axis evaluator has not scored the final result yet.

## 2. OthmanAdi/planning-with-files
- **Result:** Used
- **Version and licence:** 82adfce1, MIT
- **What was done:** `task_plan.md`, `findings.md` and `progress.md` are kept in its form and were updated in every session.
- **Where to see it:** Those three files
- **Not done, or limits:** None.

## 3. walkinglabs/learn-harness-engineering
- **Result:** Used
- **Version and licence:** fe2c4ebd, MIT
- **What was done:** Start-of-session and end-of-session routine, `init.sh` as the single check command, feature list and hand-off file.
- **Where to see it:** `AGENTS.md`, `init.sh`, `feature_list.json`, `docs/harness/`
- **Not done, or limits:** None.

## 4. obra/superpowers
- **Result:** Used in part
- **Version and licence:** 522986da, MIT
- **What was done:** Its `executing-plans` skill was loaded and followed: work on a branch, written rulings, proof before any claim.
- **Where to see it:** Branch `centre-of-gravity`; rulings in `task_plan.md`
- **Not done, or limits:** Its ledger scripts and test-first steps were not used. Its `brainstorming` skill asks the owner questions first; skipped because the owner said to decide alone.

## 5. multica-ai/andrej-karpathy-skills
- **Result:** Followed, nothing copied
- **Version and licence:** 2c606141, none found
- **What was done:** No licence, so nothing was copied. Its plain principles (state assumptions, smallest change, verify) were kept in mind only.
- **Where to see it:** Nothing to show
- **Not done, or limits:** Cannot be proved; listed for honesty.

## 6. mattpocock/skills
- **Result:** Used
- **Version and licence:** 9ea1c1c1, MIT
- **What was done:** Decision records 0006 and 0007 are written in its format.
- **Where to see it:** `docs/adr/`
- **Not done, or limits:** None.

## 7. google/elephant-goldfish-model
- **Result:** Used
- **Version and licence:** b60338cd, Apache-2.0
- **What was done:** Its review stages 6, 7 and 9 were applied to the written design by a separate reader: 3 high and 3 medium faults, all answered.
- **Where to see it:** `docs/evidence/review-design-2-2026-12-23.md`
- **Not done, or limits:** Stages 5 and 8 and its fix loops were skipped.

## 8. VoltAgent/awesome-design-md
- **Result:** Used
- **Version and licence:** 990a5dcc, MIT
- **What was done:** `docs/DESIGN.md` was rewritten in the exact section order of its GitHub design file. Only the format was copied.
- **Where to see it:** `docs/DESIGN.md`; rule sheet
- **Not done, or limits:** Its file describes GitHub's marketing pages, not the app, so its colours were not taken. Where it asks for capital-letter labels we follow hallmark instead.

## 9. nextlevelbuilder/ui-ux-pro-max-skill
- **Result:** Used in part
- **Version and licence:** 96cb3933, MIT
- **What was done:** Dark colours follow the roles and lightness steps of colors.csv line 195 (dark grey rather than black, amber for the centre), with the hue moved to night blue. Type follows typography.csv lines 32 and 10 (IBM Plex Sans with a mono face). The turning stars follow motion.csv line 19 (one layer, off switch).
- **Where to see it:** Token block in `site/src/styles.css`; `docs/DESIGN.md`
- **Not done, or limits:** Its ux-guidelines.csv and charts.csv are not in our copy, so no rows from them could be used. Its search scripts were not run.

## 10. garrytan/gstack
- **Result:** Used in part
- **Version and licence:** 00e5381e, MIT
- **What was done:** Three different looks were drawn and the owner's taste written down, as its first three steps ask.
- **Where to see it:** `docs/design/variants/`
- **Not done, or limits:** Only its section headings were read and its tools were not run. The owner judged the three looks as training, not as the result.

## 11. anthropics/skills
- **Result:** Used
- **Version and licence:** 719bc4d7, Apache-2.0 for many skills; no top-level licence file
- **What was done:** Followed as an installed skill: ground the design in the subject, plan colours and type, review the plan against the brief, build, then judge from real screenshots and cut.
- **Where to see it:** The page itself; `docs/evidence/screens/`
- **Not done, or limits:** None.

## 12. Nutlope/hallmark
- **Result:** Used
- **Version and licence:** 04977e15, MIT
- **What was done:** Its floor was applied while building (tokens only, no capital-letter labels, content readable without JavaScript, headline visible at 1280 by 720, never an invented number) and then answered question by question by the independent design reviewer.
- **Where to see it:** `docs/evidence/review-build-design-2026-12-23.md`
- **Not done, or limits:** Its reference files (the full gate list) are not in our copy. Its limit of about 80 words per screen is not met (about 140) and cannot be for a list.

## 13. cathrynlavery/diagram-design
- **Result:** Used
- **Version and licence:** aadb0331, MIT
- **What was done:** The sky follows its rules: few things per view, an overview first, a text twin of everything, complete without JavaScript or motion, only relations the data holds.
- **Where to see it:** `site/src/space.js`; rule sheet; review file
- **Not done, or limits:** Home shows 11 jobs, two over its limit of nine (decision 7). Its original checklist file is missing; the reviewer used the one assembled from its main file.

## 14. emilkowalski/skills
- **Result:** Used
- **Version and licence:** 82d613b2, MIT
- **What was done:** Motion was built to its rules: only position and opacity, 200 ms, 30 ms steps, forward and back in opposite directions, none for keyboard moves, nothing clickable drifts. The independent reviewer answered its ten standards: all ten pass, verdict Approve.
- **Where to see it:** `site/src/space.css`; `docs/evidence/review-build-code-2026-12-23.md`
- **Not done, or limits:** Two of its reference files are missing from our copy. Checked on a desktop browser only, not on a phone.

## 15. lucide-icons/lucide
- **Result:** Used
- **Version and licence:** 92e9f31, ISC
- **What was done:** 13 more icons were copied (jobs, back, pause, list, keyboard), each with its fingerprint.
- **Where to see it:** `site/src/icons.svg`; `docs/evidence/lucide-fingerprints-2026-12-23.txt`
- **Not done, or limits:** None.

## 16. nexu-io/open-design
- **Result:** Read, not used
- **Version and licence:** 7971011f, Apache-2.0
- **What was done:** Its 'colorful' colour file is light-only and orange, and disagrees with its own design file (blue). Taking it would have worked against eye comfort, so nothing was copied.
- **Where to see it:** Rule sheet `docs/research/rules/nexu-io__open-design.md`
- **Not done, or limits:** Replaced by step 9's colour rows.

## 17. kaankiziltug/logo-design-skill
- **Result:** Used in part
- **Version and licence:** 9e92d677, MIT
- **What was done:** Three marks were drawn in black on its 256 grid, looked at in black, reversed and at 16 pixels, and one was chosen: a centre, an open orbit, one body in the gap.
- **Where to see it:** `docs/design/mark/`
- **Not done, or limits:** Its process says to stop and wait for approval; the owner had said to decide alone. Its reference files are missing. Nobody checked that the mark is unlike existing logos.

## 18. AgriciDaniel/claude-obsidian
- **Result:** Used in part
- **Version and licence:** fa715699, MIT
- **What was done:** Each repository's record file is treated as a note and all 575 are checked on every build the way its lint works: a title, four parts, no empty part, no dead link, no orphan.
- **Where to see it:** `pipeline/verify.py` (six new checks)
- **Not done, or limits:** Its note format (front matter, double-bracket links) was not adopted; the records keep plain Markdown links. Its own lint program is not in our copy.

## 19. DietrichGebert/ponytail
- **Result:** Used
- **Version and licence:** c0184881, MIT
- **What was done:** The independent code review followed its order (correct, safe, load, tests, speed, lean) and named dead code; 11 findings, all answered; about 30 lines removed.
- **Where to see it:** `docs/evidence/review-build-code-2026-12-23.md`
- **Not done, or limits:** The hidden feed, follow and notes code is still in the page (the owner's 'hidden, not removed').

## 20. mvanhorn/last30days-skill
- **Result:** Not run yet
- **Version and licence:** d95277f2, MIT
- **What was done:** Read only. It needs the internet (Reddit, Hacker News, GitHub and others), Python 3.12 or newer, and it writes into the home folder. Our rule is to name the sites before any run with network access.
- **Where to see it:** Rule sheet `docs/research/rules/mvanhorn__last30days-skill.md`
- **Not done, or limits:** Waiting for the owner's yes to the listed sites.

## 21. Illyism/seo-skills
- **Result:** Used in part
- **Version and licence:** 2a9cbc69, MIT
- **What was done:** The build now refuses a title outside 40 to 55 characters or a description outside 135 to 155; the page's main content is in the HTML; every count comes from the data.
- **Where to see it:** `pipeline/build.py`
- **Not done, or limits:** 8 of its 32 guides were read into the sheet. The site is one page, so its advice on links between pages does not apply yet.

## 22. zubair-trabzada/geo-seo-claude
- **Result:** Used
- **Version and licence:** 989cae01, MIT
- **What was done:** `llms.txt` is now a short guide in its structure (title, one quoted line, 14 entries of 15 to 29 words), with one file per job and the long list moved to `llms-full.txt`. A check keeps it that way.
- **Where to see it:** `site/dist/llms.txt`, `api/j/*.md`; `pipeline/verify.py`
- **Not done, or limits:** Parts of its long guides were read only in part.

## 23. blader/humanizer
- **Result:** Used
- **Version and licence:** 772ddef0, MIT
- **What was done:** Its 26 habits were checked against every new sentence a visitor reads (about 60 strings). None needed rewriting for style; four were corrected for accuracy.
- **Where to see it:** `data/jobs.json`, `data/categories.json`, `site/src/space.js`
- **Not done, or limits:** Text that was already on the site (About, For your AI) got only small corrections.

## 24. pbakaus/impeccable
- **Result:** Used
- **Version and licence:** 3c761b60, Apache-2.0
- **What was done:** The independent design reviewer scored its ten heuristics: 27 of 40 ('Acceptable', one point under 'Good') before the fixes, with 23 findings. All four serious ones and most others are fixed.
- **Where to see it:** `docs/evidence/review-build-design-2026-12-23.md`
- **Not done, or limits:** Not scored again after the fixes. Its rule 'at most four choices' is met only by grouping.

## 25. addyosmani/agent-skills
- **Result:** Used
- **Version and licence:** 702dac3b, MIT
- **What was done:** Its accessibility list was answered by the reviewer, and a browser test that can be run again covers keyboard, focus, announcements, zoom, reduced motion and no-JavaScript: 35 checks pass.
- **Where to see it:** `tests/browser_check.py`; `docs/evidence/browser-check-2026-12-23.json`
- **Not done, or limits:** Not tested with a screen reader by anyone. No automatic accessibility scanner was run (installing one was outside what the owner allowed).

## 26. cloudflare/security-audit-skill
- **Result:** Used
- **Version and licence:** ff8913ca, MIT
- **What was done:** The independent reviewer went through its phases on the new code: every place where outside text or the address reaches the page was traced. Confirmed findings: none.
- **Where to see it:** `docs/evidence/review-build-code-2026-12-23.md`
- **Not done, or limits:** Its companion files are missing from our copy. Server headers cannot be seen from the repository.

## 27. affaan-m/ECC
- **Result:** Used in part
- **Version and licence:** c2b761e6, MIT
- **What was done:** Two ECC roles reviewed the build (see steps 14, 19, 24 to 26).
- **Where to see it:** Same review files
- **Not done, or limits:** Its agent-evaluator has not yet scored the whole result on its five axes.

## 28. Auriti-Labs/geo-optimizer-skill
- **Result:** Not run yet
- **Version and licence:** a8074e40, MIT
- **What was done:** Read only. It can only measure a public address, and the new screen is not published yet. Checks it would make that we could build in (title, description, llms.txt) are in the build.
- **Where to see it:** Rule sheet
- **Not done, or limits:** Run it on the public site before and after the new screen is published.

## 29. Forward-Future/loopy
- **Result:** Used
- **Version and licence:** 75966cbd, MIT
- **What was done:** The five-minute update loop is written down in its format, with its named end states.
- **Where to see it:** `docs/loops/update-live-facts.md`
- **Not done, or limits:** Its run-record layout file is missing from our copy.
