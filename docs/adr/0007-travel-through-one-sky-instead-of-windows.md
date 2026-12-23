# 7. Travel through one sky instead of opening windows

Date: 2026-12-23. Status: accepted. Changes decision 6 (two rings with windows).

## Context
After seeing three still pictures, the owner said they were "a training… far from the final version", gave the design to the work ("You are free… think by yourself"), and described what matters: "the experience of the travel to the information", "handy, clear, not a lot of windows", "like in the stars… they put the cursor and they enter and they go back", and colours and content that are friendly for people who live on screens. The repos' rules, read into `docs/research/rules/`, added limits: few things per view (diagram-design: nine), group when there are more than four choices (impeccable), nothing clickable should drift (emilkowalski, agent-skills), and everything must work as plain text (hallmark, diagram-design).

## Decision
- One sky. Home shows the 11 jobs in three families around the centre, with each job's own categories as small coloured dots on the outer ring. Entering a job makes it the centre with its main categories around it. Entering a category shows its eight strongest repositories as stars. Entering a repository shows its record in the list column. No window opens on top of anything.
- The list column (the guide) is the real content: every place is a normal link with its own address; the sky is a picture of the same items for people who use a pointer.
- The way back is always the same: the trail, the centre, Escape, or the browser's Back button.
- The 34 categories no longer share one ring with names written around it. They are reached through their job, or through "By category" in the guide.
- Dark by default and never pure black; light when the visitor's system asks for it; a gold centre; category colours adjusted by the build to stand out in both themes.
- Only decoration turns (one slow layer of stars, with a stop button). Things that can be clicked stay still.

## Consequences
- The pictures in `docs/design/variants/` are history; `docs/design/centre-of-gravity.md` describes the earlier two-ring design and is kept for the record. `docs/DESIGN.md` is the current design.
- The feed, follow and notes code is still in the page but hidden. Removing it is a later, separate step.
- Home shows 11 jobs, two more than diagram-design's limit of nine. Accepted, because a visitor is looking for their own job and the families give the eye three groups first.
