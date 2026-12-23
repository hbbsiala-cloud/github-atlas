# Design: the centre of gravity

Status: APPROVED by the owner on 23 December 2026 (draft 2). His answers to the calls are at the end. Written by following obra/superpowers `brainstorming`; reviewed by an independent reader working from ECC's role files (`docs/evidence/review-design-2026-12-23.md`).

## What the owner asked, played back
- One clear place for everything about AI projects on GitHub.
- We are the centre. Everything circles around the centre, in colour.
- A visitor enters by job, by category, or both mixed.
- Opening anything shows a window with all that relates to it, for the visitor and for the visitor's AI.
- The social extras (feed, follow, notes) were added too early and are set aside.

## First screen
- **Centre:** the words "Center of Gravity" with one line under it: how many repositories, and when the facts were last refreshed.
- **Inner ring: 11 jobs.** **Outer ring: 34 categories**, each in its own colour.
- **Every ring item has the same size of slot**, big enough to press (at least 32 pixels) and to read its name. How many repositories a category holds is shown as a number and as the thickness of its coloured band, not as the width of its slot. (Sized by count, the smallest category, Backup with 2 repositories, would be about 7 pixels wide.)
- **Where each category sits:** beside its main job. Every category has exactly one main job, written by hand in `data/jobs.json` under `main` so the owner can check and change it (for example: Design and media sits with Designer or creator; Social media with Social media manager). A job can still list more categories than its main ones; those show in its window, not on the ring. "Other and unclear" has no job.
- **One ring is enough:** tested with the real names, 34 equal slots measure 74 pixels each on a ring 800 pixels across.
- **Which layout a screen gets** (the rule covers height as well as width):
  - at least 1100 pixels wide and 900 high: the full ring with the names written around it;
  - at least 900 wide, but lower than 900: the whole ring on the left with numbers on the jobs, and every job and category named in a list on the right (drawn at 1280 by 720, where names written around the ring would shrink to about 7 pixels);
  - narrower than 900: the phone layout below.
- **Motion:** both rings turn together as one piece, slowly, so a category never leaves its job. They stop when the pointer or keyboard focus is on them, and a pause button is always visible (touch screens have no pointer to rest). A name never turns upside down: it flips as it crosses the top or the bottom. People who ask their device for less motion get still rings.
- **A switch above the rings** with three positions, and a search box that is always visible:
  - **Both** (the start position): jobs inside, categories outside.
  - **Jobs:** only the job ring, larger.
  - **Categories:** only the category ring or rings, larger.

## What happens when you pick something
Everything that can be picked opens a window. On a wide screen the window is a panel at the side, so the lit-up rings stay in view; on a phone it covers the screen. One window is open at a time: a new pick replaces it, and the back button returns to the one before. Every window has a visible close button.
- **A job:** its categories light up on the rings and the others fade. The window shows the job, its categories, and its strongest repositories.
- **A category:** the window shows a one-line description, its repositories ordered by strength of evidence, and three filters: what people say, security check, and created in 2026 or earlier.
- **A repository:** the window shows its record:
  1. what it does, in one plain sentence, and who it is for;
  2. key facts: stars, last change, licence, language, latest release;
  3. what people say, with named sources;
  4. the light security check, with the version checked;
  5. videos and articles;
  6. related repositories (same maker, same category, similar purpose);
  7. two buttons: open on GitHub, and copy a brief for my AI.
- A window closes with Escape or the back button, and every window has its own link.
- Four categories belong to no job today (50 repositories). Three get a job: lists go to developer and everyday user, finance to founder and data analyst, hardware and robotics to scientist and developer. "Other and unclear" stays reachable through Categories and search only.

## Phones
- On top: the search box and a List button, then the centre with the 34 category colours around it as a picture (not for pressing).
- "Your job": the 11 jobs in one row that scrolls sideways; the edge fades to show there is more.
- Under it: the picked job's categories as rows, main ones first, each with its colour, name and count. Before a job is picked, the rows show the largest categories.
- One button opens all 34 categories. The three-position switch is not shown on phones: the job row and this button do its work.

## Colour rules (measured on 23 December, before the look is chosen)
- Words sit on a category colour only where white or dark ink reaches a contrast of 4.5 to 1. Four of the 34 colours reach neither (lowest 4.12), so names sit beside the colour, never on it.
- A coloured shape must stand out from the page at 3 to 1. Today 8 colours fail on the night background, 2 on white and 4 on pale blue. After the owner picks a look, those shades are adjusted for that background and `pipeline/contrast.py` checks every category colour on every run.

## How full the windows will be on day one
Stated plainly, of 575 repositories today:
- every one has its description, category and live facts;
- 69 have "what people say";
- 27 have a security check;
- 72 have videos or articles.
So most repository windows will show "not collected yet" in three of their seven parts until phase D of the use plan fills them.
Of the 34 categories, 25 have no one-line description yet; writing them is a task in the plan.

## For the visitor's AI
- The record exists as one plain file per repository, per category and per job, plus an index and `llms.txt`, all built from the same data as the page.
- One difference is kept on purpose: videos found automatically are shown on the page but left out of the AI files until a person has looked at them (decision record 0002).

## What happens to each part of today's site
| Today | In the new design |
|---|---|
| Feed (the start page today) | Hidden. The centre becomes the start page |
| Follow, visitor notes | Hidden |
| Explore (rows) | Stays as "List", the second way in for keyboards, screen readers and people who prefer a table |
| Picks | Becomes a filter inside List and inside the windows |
| Map | Replaced by the centre |
| For your AI | Stays, linked from the centre and from every window |
| Built with | Stays as a footer link; it gains the proof for each repo used in this build |
| About | Stays as a footer link |
Nothing is deleted from the repository; hidden parts can come back.

## Limits that shape the design
- One page, no framework, no 3D engine: it must load fast and work as a single file.
- 575 repositories cannot all circle and stay readable. The rings hold jobs and categories; repositories appear inside the windows.
- On a narrow phone, rings with 45 items cannot be pressed. See the owner's call 4.
- Every ring item is a real button, reachable by keyboard in a sensible order, with a text name.
- The graphite look chosen earlier (decision record 0001, `docs/DESIGN.md`) is replaced by this design; a new decision record says so.

## The owner's answers (23 December 2026)
1. **The look:** to be chosen from the three variants in `docs/design/variants/`.
2. **Feed, follow and notes:** hidden, not removed.
3. **The words in the centre:** he proposed "Center of Gravity" and left the final choice to the work. Ruling: "Center of Gravity", with the line "AI on GitHub, in one place" where a description is needed. It says what the site is and does not suggest the site belongs to GitHub. The repository keeps its name for now.
4. **Phones:** left to the work, with one remark: jobs and categories belong close together, because each job has its own categories. Ruling: on a phone the centre sits on top with the category colours around it as a picture; jobs are a row that scrolls sideways; the picked job's categories are listed right under it; one button opens all 34 categories. Reason, measured: eleven names at a readable 12 pixels do not fit around a ring on a screen 400 pixels wide.
5. **Timing:** show the new design first; fill missing opinions afterwards.
- His remark on jobs and categories also changed the wide layout: every category now sits next to the job it serves most, so a job and its categories are neighbours on the rings.

## Not in this design
Accounts, comments, new data sources.
