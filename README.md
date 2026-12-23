# GitHub Atlas

## Where we are (for the owner)
| Question | File |
|---|---|
| What did I ask for? | `docs/BRIEF.md` (your words; the refocus is at the end) |
| What is being done right now, and what is next? | `task_plan.md` |
| What happened, session by session? | `progress.md` |
| What was learned the hard way? | `findings.md` |
| Where are we going, step by step? | `plans/centre-of-gravity.md` |
| Which repo is used for what, in which order, with what proof? | `docs/USE-PLAN.md` |
| What is the design, and why? | `docs/DESIGN.md` and decision 7 in `docs/adr/`; pictures of the real page in `docs/evidence/screens/` |
| What is done and what is not? | `feature_list.json` |
| What was done with every repository? | `docs/USE-RECORD.md` |
| How do we work, so another project can do the same? | `docs/METHOD.md` |
| What does each repository tell us to do? | `docs/research/rules/` (one short sheet each) |
| Proof of what was run or reviewed | `docs/evidence/` and `data/reviews.json` |
| Rules every AI must follow here | `AGENTS.md`, `docs/SECURITY.md` |
| The reviewers' role files (from ECC) | `.claude/agents/` |

GitHub projects in plain words: what each one does, who it is for, what people say, and what a light security check found.

- See it: open `site/dist/index.html` in a browser, after `sh init.sh`.
- Change data: edit the JSON files in `data/`, then `sh init.sh`.
- Refresh live facts: `python3 pipeline/update.py` (no AI; about 2.5 minutes for 548 projects without a token, seconds with one).
- Put it online: see `docs/UPDATE-SYSTEM.md`.
- Working with an AI agent: it starts from `AGENTS.md`.
