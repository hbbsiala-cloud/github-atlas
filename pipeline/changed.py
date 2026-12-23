#!/usr/bin/env python3
"""Exit 0 if the live facts differ from the last saved version in more than the time of the check.
The site is built before this runs, so it always shows the newest facts; this only keeps the
repository's history from growing by one commit every few minutes."""
import json, subprocess, sys
new = json.load(open("data/live.json"))["repos"]
try:
    old = json.loads(subprocess.run(["git", "show", "HEAD:data/live.json"], capture_output=True, text=True, check=True).stdout)["repos"]
except Exception:
    sys.exit(0)
# stars and the newest commit move all day: save when a release, licence, address or reachability changed,
# or when a project's stars moved by 2% or more
QUIET = ("stars", "head", "pushed")
core = lambda d: {k: {f: v for f, v in e.items() if f not in QUIET} for k, e in d.items()}
big = any(abs(e.get("stars", 0) - old.get(k, {}).get("stars", 0)) > 0.02 * max(1, old.get(k, {}).get("stars", 0)) for k, e in new.items() if "stars" in e)
sys.exit(0 if core(new) != core(old) or big else 1)
