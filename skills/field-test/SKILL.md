---
name: field-test
description: Tests one project on the test sheet for its job and records old way against new way. Use only on a separate test machine and only for projects that passed a light check.
---

## Rules
Never on a machine with private data. Only projects whose current version passed a light check. The owner agrees first.

## Steps
1. Take the test sheet for the project's job from `data/test_sheets.json`.
2. Do the task the old way and record the measures.
3. Do the same task with the project and record the same measures.
4. Write what was better, the same or worse, with the numbers.
5. Save the result with the date and the version tested.

## Verify
Another person could repeat the test from your notes and get a similar result.
