---
name: security-check
description: Runs the light security check on one project version. Use before recommending a project, and again when its code changed.
---

## Rules
Never run the code. Read only. Skip files over 1 MB and list them. See `docs/SECURITY.md`.

## Steps
1. Copy the newest code read-only and record the full version id and date.
2. Scan automatically for warning signs, including build files, automation files, notebooks and scripts without a file ending.
3. Read every flagged line that could harm a user: hidden code, downloads that run, data sent away, credentials read.
4. Compare outside packages (with fixed versions) to public lists of known flaws.
5. Log each alert and why it was cleared.
6. Result: `passed` if nothing harmful was found in what was read; `hold` if the main installer or core code could not be read.
7. Have a second pass re-read a sample of the alerts.
8. Save in `data/security.json`: result, sha, date, note (what a user should know), unread, packages.

## Verify
`sh init.sh` passes; the note says what was not read; the wording is "passed a light check", never "safe".
