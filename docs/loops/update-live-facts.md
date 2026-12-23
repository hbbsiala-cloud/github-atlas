# Loop: refresh live facts

Written in the loop format of Forward-Future/loopy (title, summary, useWhen, prompt, steps, verify, note, modified). The loop already runs as a GitHub Action in this repository; this file records it so a person or an AI can run or audit it by hand. The owner set the schedule; this file does not turn any schedule on.

- **title:** Refresh live facts
- **summary:** Ask GitHub for each repository's stars, forks, language, licence, last push and latest release, rebuild the page, check it, publish it.
- **useWhen:** The facts on the page are older than the owner wants, or the list of repositories changed.
- **prompt:** Run `python3 pipeline/update.py`, then `sh init.sh`. If every check passes and `data/live.json` changed, commit it as "Refresh live facts". If a check fails, change nothing and report which one.
- **steps:**
  1. Observe: read `data/live.json` (when facts were last checked) and `data/projects.json`.
  2. Choose: the repositories due for a check (a repository is marked gone only after two failures).
  3. Act: one run of `pipeline/update.py`. No AI; no other file is written.
  4. Verify: `sh init.sh` (contrast, updater tests, build, every check in `pipeline/verify.py`).
  5. Record: the commit, and the "facts from GitHub … ago" line on the page.
  6. Repeat on the schedule, or stop.
- **verifyTitle:** All checks passed
- **verifyDetail:** `sh init.sh` prints "all checks passed". The same check every time.
- **end states:** success (facts changed and published); clean no-op (nothing changed); blocked (GitHub not reachable: keep the old facts and say so on the page); failed check (publish nothing).
- **note:** An error is never reported as success. The loop never removes a repository; it only marks it not reachable.
- **modified:** 2026-12-23
