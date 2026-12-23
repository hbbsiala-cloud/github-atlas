# Session handoff (after session 7, 23 December 2026)

## Verified now
- What is currently working: the site builds from `site/src/` and `data/`; all checks pass; views look right in the emulator in dark and light.
- What verification actually ran: `sh init.sh`; pictures of six views; two rounds of independent review (findings in `data/reviews.json`).

## Changed this session
- Code or behaviour added: persona-led rebuild of the page; updater reads forks, language, topics, description and node id; approved notes drop when edited; auto-found videos kept out of AI data.
- Infrastructure or harness changes: per-job permissions, pinned actions, separate queues, offline tests, contrast script, documents rewritten to the templates.

## Broken or unverified
- Known defect: none known that blocks use.
- Unverified path: a real approved note; the first YouTube collector run; a real phone; a screen reader.
- Risk for the next session: if `data/live.json` on the site ever shows `mode: git`, GitHub rejected a query. Read the Actions log and fix the field name in `REPO_FIELDS` or in `experiences()`. (On 23 December at 18:08 UTC it ran in `api` mode.)

## Next best step
- Highest-priority unfinished feature: `note-001`.
- Why it is next: sharing is the social half of the site and has never carried a real note.
- What counts as passing: a real issue, labelled `approved`, shows on the site after a run and disappears after an edit.
- What must not change during that step: the rule that only GitHub's NOT_FOUND marks a repository as gone.

## Commands
- Startup: `sh init.sh`
- Verification: `python3 tests/test_update.py && python3 pipeline/verify.py`
- Focused debug command: `python3 pipeline/update.py --limit 5` (git mode without a token)
