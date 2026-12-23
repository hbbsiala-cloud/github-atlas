#!/usr/bin/env python3
"""Say whether the refreshed live facts are worth a commit.

Exit 0: yes, save them. Exit 3: no, only stars, forks or newest commits moved a little.
Any other exit code is a crash and must stop the workflow (a crash is not "no change").
The site is built before this runs, so it always shows the newest facts; this only keeps the
repository's history from growing by one commit every few minutes."""
import json, subprocess, sys
new = json.load(open("data/live.json"))["repos"]
# a new change-log line must be saved together with the facts it describes, or it would be written again tomorrow
if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "data/changelog.json"]).returncode != 0:
    sys.exit(0)
try:
    old = json.loads(subprocess.run(["git", "show", "HEAD:data/live.json"], capture_output=True, text=True, check=True).stdout)["repos"]
except Exception:
    sys.exit(0)
QUIET = ("stars", "forks", "head", "pushed", "desc", "topics")
core = lambda d: {k: {f: v for f, v in e.items() if f not in QUIET} for k, e in d.items()}
big = any(abs(e.get("stars", 0) - old.get(k, {}).get("stars", 0)) > 0.02 * max(1, old.get(k, {}).get("stars", 0)) for k, e in new.items() if "stars" in e)
sys.exit(0 if core(new) != core(old) or big else 3)
