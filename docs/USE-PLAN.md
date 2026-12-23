# Use plan: which repo, in which order, and what it produces

Written 23 December 2026 for the centre-of-gravity redesign. Source: `data/use_plan.json`. A repo counts as used only when it is run, followed step by step, or copied. 'Inspired' does not count.

Rule still in force: no program from a catalogued repo is run without the owner's yes. Steps that need it say so.

## A. Organise the work

### 1. affaan-m/ECC

- Version read: `c2b761e6b5`; version checked and run: `88e768f596`. Licence: MIT.
- How: **Follow now; Run with owner's yes**
- Their files: agents/planner.md, architect.md, code-reviewer.md, security-reviewer.md, a11y-architect.md, agent-evaluator.md; skills/search-first, blueprint, verification-loop; commands/checkpoint, harness-audit
- What I do: Give each role file to an independent reviewer or planner as its instructions. Search before writing anything new. Write the construction plan in its blueprint form (3 to 12 steps, each with its own brief and exit check, reviewed by a second reader). Run its verification phases before every checkpoint.
- It produces: plans/centre-of-gravity.md; a checkpoint log; reviewer reports scored on its five axes
- Proof: Plan file with the reviewer's findings; checkpoint log lines; each report names the role file and version it used
- Limits: Its installer (dry run first) and its harness-audit scorecard are programs: they wait for the owner's yes. ECC's own rule says not to hand-copy its files, so nothing is copied until then.
- **Status (23 December):** In use. Version checked and run: 88e768f. Scorecard run with no network and no credentials: 15 of 39 before, 22 of 39 after. Installer run as a dry run only (77 copy operations on its smallest profile); not applied, because it brings far more than this project needs. Six role files copied to .claude/agents/. An independent reviewer is working from three of them. Evidence: docs/evidence/ecc-*.


### 2. OthmanAdi/planning-with-files

- Version read: `82adfce16f`. Licence: MIT.
- How: **Follow**
- Their files: skills/planning-with-files/SKILL.md
- What I do: Keep three files for this redesign: the plan with one 'next step', the findings, and the progress. Reread the plan before every major decision and when a request changes.
- It produces: task_plan.md, findings.md (progress.md exists)
- Proof: The three files, updated at each step, in the commit history
- Limits: Its helper scripts are not run; the files are kept by hand.
- **Status (23 December):** In use. task_plan.md and findings.md written; progress.md continues.


### 3. walkinglabs/learn-harness-engineering

- Version read: `fe2c4ebd20`. Licence: MIT.
- How: **Copy (in place)**
- Their files: its repository template
- What I do: Already in the project. Update the feature list and the handoff note to the new goal.
- It produces: feature_list.json, docs/harness/*
- Proof: Diff of those files
- **Status (23 December):** In place. feature_list.json and the handoff note updated to the new goal.


### 4. obra/superpowers

- Version read: `522986dabe`. Licence: MIT.
- How: **Follow**
- Their files: skills/brainstorming, writing-plans, executing-plans, verification-before-completion, requesting-code-review
- What I do: Brainstorm with the owner, play the idea back, write a short design document, get approval, then write the plan and execute it task by task. Before any 'done': name the command that proves it, run it fresh, read the whole output, only then claim.
- It produces: docs/design/centre-of-gravity.md, approved by the owner; a task list
- Proof: The design document with the owner's approval noted; for each claim, the command and its output
- **Status (23 December):** In use. Design approved by the owner on 23 December; the installed superpowers skill `executing-plans` is loaded for the build (work on a branch, rulings written down, proof before any claim).

### 5. multica-ai/andrej-karpathy-skills

- Version read: `2c60614193`. Licence: none found.
- How: **Follow (nothing copied)**
- Their files: CLAUDE.md: four principles
- What I do: Work by its four rules: think before coding, simplicity first, surgical changes, goal-driven execution.
- It produces: Smaller, targeted changes
- Proof: A line in each task record saying which rule shaped the change
- Limits: No licence, so its text is not copied into the project.
- **Status (23 December):** In use as working rules. Example: the full ECC install was refused in favour of six files (simplicity first, surgical changes).


### 6. mattpocock/skills

- Version read: `9ea1c1c10c`. Licence: MIT.
- How: **Follow**
- Their files: skills for domain language and decision records
- What I do: Keep one glossary and one decision record per decision, in its formats.
- It produces: GLOSSARY.md, docs/adr/00NN-centre-of-gravity.md
- Proof: The decision record
- **Status (23 December):** In use. Decision record 0006 written in its format.

## B. Design before code

### 7. google/elephant-goldfish-model

- Version read: `b60338cdfb`. Licence: Apache-2.0.
- How: **Follow**
- Their files: skills/egm/SKILL.md, skills/egm-review/SKILL.md
- What I do: Put the written design through its review stages before any code is written.
- It produces: Review findings and a revised design document
- Proof: Findings list with what changed for each
- **Status (23 December):** Used once. A second reviewer followed its review stages 6, 7 and 9 on the design and found 3 high and 3 medium faults; five are fixed and one waits for the look (docs/evidence/review-design-2-2026-12-23.md). Its stages 5 and 8 and its fix loops were not used.

### 8. VoltAgent/awesome-design-md

- Version read: `990a5dcc99`. Licence: MIT.
- How: **Copy the format; read one file**
- Their files: design-md/github/DESIGN.md
- What I do: Read GitHub's design file as the reference for a site whose centre is GitHub. Write our own DESIGN.md in the same sections.
- It produces: DESIGN.md at the project root
- Proof: Our file, section for section against theirs
- **Status (23 December):** Started. GitHub's design file was read for its sections (overview, colours, typography, layout, depth, shapes, components, do and don't). Ours is rewritten in those sections after the owner picks a look.

### 9. nextlevelbuilder/ui-ux-pro-max-skill

- Version read: `96cb393334`. Licence: MIT.
- How: **Follow; read its data tables**
- Their files: its skill file; data/colors.csv, typography.csv, charts.csv, motion.csv, ux-guidelines.csv
- What I do: Choose palette, type pairing and chart forms from its tables for a data-explorer product, and record which rows were chosen.
- It produces: The colour and type choices in DESIGN.md
- Proof: Row references from its tables
- Limits: Its search script is a program; I read the tables directly instead.
- **Status (23 December):** Started. Its colour and type tables were read (colour rows 7, 81 and 83; type rows 3, 9 and 13 were the candidates). Not applied yet: the final choice follows the owner's pick.

### 10. garrytan/gstack

- Version read: `00e5381e83`. Licence: MIT.
- How: **Follow, in part**
- Their files: design-shotgun/SKILL.md (steps 1 to 3), design-review/SKILL.md
- What I do: Gather context and the owner's taste, then build three different looks of the centre view for the owner to choose from.
- It produces: Three variants shown side by side; the owner's choice recorded
- Proof: The three pictures and the choice
- Limits: Its own browser program is not run; my test viewer takes its place.
- **Status (23 December):** Used in part. Three looks were made and the owner's taste written down, as its first three steps ask. Its own tools were not run and only its section headings were read.

### 11. anthropics/skills

- Version read: `719bc4d770`. Licence: Apache-2.0 for many skills; no top-level licence file.
- How: **Follow**
- Their files: skills/frontend-design/SKILL.md
- What I do: Ground the design in the subject, plan, review against the brief, build, then cut what does not earn its place.
- It produces: The chosen variant, refined
- Proof: Its self-critique list, answered
- **Status (23 December):** In use. The installed `frontend-design` skill was loaded and followed for the three looks: plan, review against the brief, build, critique from pictures.

### 12. Nutlope/hallmark

- Version read: `04977e15f3`. Licence: MIT.
- How: **Follow**
- Their files: skills/hallmark/SKILL.md
- What I do: Use its build steps as the gate against a generic look on the chosen variant.
- It produces: A page that passes its gate
- Proof: Its checklist, answered

## C. Build the centre and the window

### 13. cathrynlavery/diagram-design

- Version read: `aadb0331b3`. Licence: MIT.
- How: **Follow**
- Their files: skills/diagram-design/SKILL.md and its references
- What I do: Draw the centre as one accessible drawing: a limit on items per ring, an overview first and detail in the window, title and description for screen readers.
- It produces: The centre view
- Proof: Its pre-output checklist, done by a reviewer

### 14. emilkowalski/skills

- Version read: `82d613b20a`. Licence: MIT.
- How: **Follow**
- Their files: skills/choreograph, animation-performance, review-animations
- What I do: Decide what moves, in what order and how much it overlaps; animate only properties that stay smooth; then review the motion against its ten standards.
- It produces: The circling motion and the opening window
- Proof: Its findings table and verdict

### 15. lucide-icons/lucide

- Version read: `not recorded`. Licence: ISC.
- How: **Copy**
- Their files: icon drawing files
- What I do: Icons for categories, jobs and the window.
- It produces: site/src/icons.svg
- Proof: File fingerprints

### 16. nexu-io/open-design

- Version read: `7971011f71`. Licence: Apache-2.0.
- How: **Copy**
- Their files: its 'colorful' colour and corner values
- What I do: Bring colour back from its values, adjusted to the owner's choice.
- It produces: Colour values in the stylesheet
- Proof: File fingerprints and NOTICE.md

### 17. kaankiziltug/logo-design-skill

- Version read: `9e92d677c1`. Licence: MIT.
- How: **Follow**
- Their files: skills/logo-design/SKILL.md
- What I do: Draw the mark that sits in the centre.
- It produces: The centre mark
- Proof: Drafts and the chosen one

### 18. AgriciDaniel/claude-obsidian

- Version read: `fa71569952`. Licence: MIT.
- How: **Follow**
- Their files: skills/wiki-ingest, wiki-lint, wiki-query
- What I do: Keep one linked note per repository with its sources: what it is, videos, articles, what people say, security, related repositories. The window shows that note.
- It produces: One record per repository, feeding the window and the AI files
- Proof: Its lint step, run over the records

### 19. DietrichGebert/ponytail

- Version read: `c01848810e`. Licence: MIT.
- How: **Follow**
- Their files: skills/ponytail-review/SKILL.md
- What I do: Review my code in its four steps and cut it to the simplest version that works.
- It produces: Shorter code
- Proof: Line counts before and after, with the review notes

## D. Fill in the information

### 20. mvanhorn/last30days-skill

- Version read: `d95277f2d6`. Licence: MIT.
- How: **Run, with owner's yes**
- Their files: skills/last30days/SKILL.md and its program
- What I do: Gather what people said, per source, for the repositories that have no verdict.
- It produces: New verdicts with sources
- Proof: The command, its output and the verdicts
- Limits: A program, and some sources need keys.

### 21. Illyism/seo-skills

- Version read: `2a9cbc690e`. Licence: MIT.
- How: **Follow**
- Their files: its 32 guides
- What I do: Make each record easy for search and AI tools to read.
- It produces: Clean pages and data files
- Proof: Each guide used, named in the record

### 22. zubair-trabzada/geo-seo-claude

- Version read: `989cae01e8`. Licence: MIT.
- How: **Follow**
- Their files: its guide for AI-readable files
- What I do: Write the files a visitor's AI reads.
- It produces: llms.txt and one brief per repository
- Proof: Files checked against its guide
- Limits: Its scripts are not run.

### 23. blader/humanizer

- Version read: `772ddef05e`. Licence: MIT.
- How: **Follow**
- Their files: SKILL.md
- What I do: Edit every text a visitor reads: start with the reader, protect meaning, remove the habits it lists.
- It produces: Edited site text
- Proof: Before and after of changed lines

## E. Check everything

### 24. pbakaus/impeccable

- Version read: `3c761b60f7`. Licence: Apache-2.0.
- How: **Follow**
- Their files: skills/impeccable/reference/critique.md, critique-rubric.md, audit.md, polish.md
- What I do: Critique the finished page with its rubric, audit it, then polish what it finds.
- It produces: A scored critique and a fixed page
- Proof: The rubric scores before and after

### 25. addyosmani/agent-skills

- Version read: `702dac3bb2`. Licence: MIT.
- How: **Follow**
- Their files: skills/accessibility-engineering, browser-testing-with-devtools
- What I do: Audit the page for keyboard, screen reader and contrast, and test it in a real browser view.
- It produces: Accessibility fixes
- Proof: Audit results
- Limits: Its audit tools are programs; I use my test viewer and a manual check unless the owner allows them.

### 26. cloudflare/security-audit-skill

- Version read: `ff8913ca90`. Licence: MIT.
- How: **Follow**
- Their files: skills/security-audit/SKILL.md
- What I do: An independent reviewer audits the new code in its six phases.
- It produces: Findings, fixed or recorded
- Proof: Findings list in data/reviews.json

### 27. affaan-m/ECC

- Version read: `c2b761e6b5`. Licence: MIT.
- How: **Follow**
- Their files: agents/agent-evaluator.md, code-reviewer.md, security-reviewer.md
- What I do: Independent reviewers score the whole result on its five axes and review the code with its checklist. High findings need proof.
- It produces: Final review reports
- Proof: Scores and findings, each naming file and line

### 28. Auriti-Labs/geo-optimizer-skill

- Version read: `a8074e406d`. Licence: MIT.
- How: **Run, with owner's yes**
- Their files: its audit program
- What I do: Measure how well AI tools can read the live site, before and after.
- It produces: A score
- Proof: The two scores
- Limits: A program.

### 29. Forward-Future/loopy

- Version read: `75966cbd57`. Licence: MIT.
- How: **Follow (in place)**
- Their files: its loop format
- What I do: Keep the update loop running after the build.
- It produces: skills/update-loop
- Proof: Already recorded
