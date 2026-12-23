---
name: update-loop
description: Keeps the catalogue fresh, one measured step at a time. Use on a schedule or when asked to update.
---

## The loop
1. Run `python3 pipeline/update.py`, then `sh init.sh`.
2. Read the new lines in `data/changelog.json`.
3. Take the single most useful next step:
   - a project is gone: confirm, then mark it in its description or remove it with the owner's agreement;
   - a checked project changed: queue it for `security-check`;
   - nothing changed: pick the most-starred project that is "not searched" and run `people-say`.
4. `sh init.sh` must pass. If not, undo the step.
5. Write one line in `progress.md`.

## Stop when
The time or usage budget for the session is spent, or two rounds in a row change nothing.
