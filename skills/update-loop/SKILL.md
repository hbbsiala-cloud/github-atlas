---
name: update-loop
description: Keeps the catalogue fresh, one measured step at a time. Use on a schedule or when asked to update.
---

## Overview
Scripts refresh facts every few minutes without AI. This loop is for the judgement work that follows: one step per round, verified, logged (idea from Forward-Future/loopy).

## When to Use
- On a schedule the owner agreed to.
- When asked to update the catalogue.

## The Process
1. Run `python3 pipeline/update.py`, then `sh init.sh`.
2. Read the new lines in `data/changelog.json`.
3. Take the single most useful next step: a project is gone (confirm, then ask the owner before removing); a checked project changed (queue it for `security-check`); otherwise run `people-say` on the most-starred project without a verdict.
4. `sh init.sh` must pass. If not, undo the step.
5. Write one line in `progress.md`.

## Common Rationalizations
| Excuse | Reality |
|---|---|
| I can do three steps this round | One step, verified. Then the next round. |
| The check failed on something unrelated | Repair it first. A red check hides the next fault. |

## Red Flags
- Two rounds in a row changed nothing: stop.
- The usage budget for the session is spent: stop.

## Verification
- [ ] `sh init.sh` passes.
- [ ] `progress.md` has one new line per round.
