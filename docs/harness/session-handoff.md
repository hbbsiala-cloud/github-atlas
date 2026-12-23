# Session handoff (after session 11, 23 December 2026)

## Verified now
- What is currently working: on the branch `centre-of-gravity`, the new first screen (one sky: home, job, category, repository) builds from `site/src/` and `data/`; the list view, Picks, For your AI and About still work; both themes pass the contrast check.
- What verification actually ran: `sh init.sh` (all checks passed); `python3 tests/browser_check.py` (35 checks, 0 failed); pictures looked at for four views at four widths; two independent reviews with 34 findings, answered in `docs/evidence/review-build-*.md`.

## Changed this session
- Code or behaviour added: `site/src/space.js` and `space.css` (the map); `pipeline/colour.py` (category colours per theme); short `llms.txt`, `llms-full.txt`, one file per job; record lint and other checks in `pipeline/verify.py`; `tests/browser_check.py`.
- Infrastructure or harness changes: rule sheets for 18 repositories in `docs/research/rules/`; `docs/METHOD.md`; `docs/USE-RECORD.md`; decision 7; loop record in `docs/loops/`.

## Broken or unverified
- Known defect: none known that blocks use. The hidden feed, follow and notes code is still in the page and cannot run.
- Unverified path: a screen reader; a real phone; forced colours; the public home page seen fresh in a browser (published on 23 December as cf10d46; only a new data file was confirmed from here); a second scoring after the fixes.
- Risk for the next session: `main` keeps receiving "Refresh live facts" commits to `data/live.json`; merge or rebase before publishing. `docs/design/centre-of-gravity.md` and `docs/PERSONA.md` describe earlier designs; `docs/DESIGN.md` and decision 7 are current.

## Next best step
- Highest-priority unfinished feature: the owner's look at the public site (published 23 December), then geo-optimizer on the public address.
- Why it is next: nothing else can be measured on the public site (geo-optimizer, real phones) until it is published, and the owner decides when.
- What counts as passing: the owner says publish; `sh init.sh` and the browser test pass on the merged code; the public page shows the map.
- What must not change during that step: the rule that only GitHub's NOT_FOUND marks a repository as gone; the run rules in `docs/SECURITY.md`.

## Commands
- Startup: `sh init.sh`
- Verification: `python3 tests/test_update.py && python3 pipeline/verify.py`, then `python3 tests/browser_check.py docs/evidence/screens` (needs Chrome and Playwright)
- Focused debug command: `python3 pipeline/update.py --limit 5` (git mode without a token)
