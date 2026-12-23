# Clean state checklist

Tick every line before ending a session.

- [ ] `sh init.sh` still works from a fresh clone.
- [ ] `python3 tests/test_update.py` and `python3 pipeline/verify.py` pass.
- [ ] `progress.md` has this session, with what was verified and how.
- [ ] `feature_list.json` says `passing` only where evidence is written down.
- [ ] No half-finished step is left undocumented.
- [ ] `data/studied_repos.json` and `data/reviews.json` match what the site really does.
- [ ] The next session can continue without manual repair.
