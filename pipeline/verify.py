#!/usr/bin/env python3
"""Checks that must pass before the site is published. Exits 1 on any failure. No network."""
import json, os, re, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json"), encoding="utf-8"))
fails = []
def check(ok, what):
    print(("PASS  " if ok else "FAIL  ") + what)
    if not ok: fails.append(what)
projects, cats, say, sec, jobs, live = (load(n) for n in ("projects", "categories", "verdicts", "security", "jobs", "live"))
names = [p["repo"] for p in projects]
check(len(names) == len(set(names)), "no project is listed twice")
check(all(re.fullmatch(r"[\w.-]+/[\w.-]+", n) for n in names), "every project name looks like owner/name")
check(all(0 <= p["cat"] < len(cats) for p in projects), "every project has a known category")
check(all(p["what"].strip() for p in projects), "every project has a description")
check(all(re.fullmatch(r"(\d{4}(-\d{2}(-\d{2})?)?)?", p["created"]) for p in projects), "every creation date is YYYY-MM-DD, YYYY-MM, YYYY or empty")
check(set(say) <= set(names), "every verdict belongs to a listed project")
check(set(sec) <= set(names), "every security result belongs to a listed project")
check(all(re.fullmatch(r"[0-9a-f]{40}", s["sha"]) and s["result"] in ("passed", "hold") for s in sec.values()), "every security result names a full version and a known result")
check(all(v["level"] in (1, 2, 3, 4, 5) and all(x["url"].startswith("https://") for x in v["sources"]) for v in say.values()), "every verdict has a known level and https sources")
check(all(0 <= c < len(cats) for j in jobs for c in j["cats"]), "every job points to known categories")
check(not any("adult" in (p.get("caution") or "").lower() for p in projects), "no project marked 'leave out' is listed")
dist = os.path.join(ROOT, "site", "dist", "index.html")
if os.path.exists(dist):
    html = open(dist, encoding="utf-8").read()
    m = re.search(r'<script type="application/json" id="data">(.*?)</script>', html, re.S)
    check(bool(m) and len(json.loads(m.group(1))["projects"]) == len(projects), "the built page holds every project")
    check("<" not in m.group(1), "page data cannot break out of its script tag")
    node = shutil.which("node")
    if node:
        js = html[html.rindex("<script>") + 8: html.rindex("</script>")]
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f: f.write(js)
        check(subprocess.run([node, "--check", f.name], capture_output=True).returncode == 0, "page script has no syntax error")
        os.unlink(f.name)
else:
    check(False, "site/dist/index.html exists (run pipeline/build.py first)")
print("\n%d failed" % len(fails) if fails else "\nall checks passed")
sys.exit(1 if fails else 0)
