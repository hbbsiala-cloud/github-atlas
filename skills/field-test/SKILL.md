---
name: field-test
description: Tests one project on the test sheet for its job and records old way against new way. Use only on a separate test machine and only for projects that passed a light check.
---

## Overview
The only skill that runs a catalogued project. It needs the owner's agreement, a machine with no private data, and a project whose current version passed a light check. No field test has been run yet.

## When to Use
- The owner asked for a field test of a named project.
- Never as a side step of another task.

## The Process
1. Confirm all three conditions above, in writing, in `progress.md`.
2. Take the test sheet for the project's job from `data/test_sheets.json`.
3. Do the task the old way and record the measures.
4. Do the same task with the project and record the same measures.
5. Write what was better, the same or worse, with the numbers, the date and the version tested.

## Common Rationalizations
| Excuse | Reality |
|---|---|
| It passed the light check, so any machine is fine | A light check is not proof of safety. Use the test machine. |
| The old-way run can be estimated | Measure both, or the comparison means nothing. |

## Red Flags
- No written agreement from the owner.
- The project's code changed since its light check.

## Verification
- [ ] Another person could repeat the test from your notes and get a similar result.
