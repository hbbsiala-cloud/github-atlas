# GitHub Atlas

GitHub projects in plain words: what each one does, who it is for, what people say, and what a light security check found.

- See it: open `site/dist/index.html` in a browser, after `sh init.sh`.
- Change data: edit the JSON files in `data/`, then `sh init.sh`.
- Refresh live facts: `python3 pipeline/update.py` (no AI; about 2.5 minutes for 548 projects without a token, seconds with one).
- Put it online: see `docs/UPDATE-SYSTEM.md`.
- Working with an AI agent: it starts from `AGENTS.md`.
