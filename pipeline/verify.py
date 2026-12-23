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
slugs = [re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", n.lower())) for n in names]
check(len(slugs) == len(set(slugs)), "no two projects share a page address")
check(all(0 <= p["cat"] < len(cats) for p in projects), "every project has a known category")
check(all(p["what"].strip() for p in projects), "every project has a description")
check(all(re.fullmatch(r"(\d{4}(-\d{2}(-\d{2})?)?)?", p["created"]) for p in projects), "every creation date is YYYY-MM-DD, YYYY-MM, YYYY or empty")
check(set(say) <= set(names), "every verdict belongs to a listed project")
check(set(sec) <= set(names), "every security result belongs to a listed project")
check(all(re.fullmatch(r"[0-9a-f]{40}", s["sha"]) and s["result"] in ("passed", "hold") for s in sec.values()), "every security result names a full version and a known result")
check(all(v["level"] in (1, 2, 3, 4, 5) and all(x["url"].startswith("https://") for x in v["sources"]) for v in say.values()), "every verdict has a known level and https sources")
check(all(0 <= c < len(cats) for j in jobs for c in j["cats"]), "every job points to known categories")
check(not any("adult" in (p.get("caution") or "").lower() for p in projects), "no project marked 'leave out' is listed")
# Everything below reaches the page as text, a link or a colour. One bad entry must fail here, not in a visitor's browser.
content, quality, pub, changelog = (load(n) for n in ("content", "quality", "experiences", "changelog"))
KINDS = {"video", "discussion", "article", "post", "official", "listing", "summary"}
okurl = lambda u: isinstance(u, str) and u.startswith("https://") and len(u) <= 300 and not re.search(r"[\s<>\"']", u)
links = [x for l in content.values() for x in l]
check(set(content) <= set(names), "every collected link belongs to a listed project")
check(all(x.get("kind") in KINDS and okurl(x.get("url")) for x in links), "every collected link has a known kind and a plain https address")
check(all(re.fullmatch(r"https://www\.youtube\.com/watch\?v=[\w-]{11}", x["url"]) for x in links if x.get("auto")), "every auto-found video points at youtube.com")
check(all(re.fullmatch(r"(\d{4}-\d{2}-\d{2})?", x.get("date", "")) for x in links), "every link date is YYYY-MM-DD or empty")
check(all(re.fullmatch(r"#[0-9a-fA-F]{6}", c.get("color", "")) for c in cats), "every category colour is a plain hex colour")
check(all(isinstance(r.get(k), (int, float)) for r in quality.get("contrast", []) for k in ("light", "dark", "need")), "contrast figures are numbers")
check(all(min(r["light"], r["dark"]) >= r["need"] for r in quality.get("contrast", [])), "every colour pair meets its contrast target")
check(all(okurl(v["release"]["url"]) or not v["release"].get("url") for v in live["repos"].values() if isinstance(v.get("release"), dict)), "every release link is a plain https address")
check(all(isinstance(l, list) and all(set(e) <= {"r", "t", "at", "via", "cmp", "n"} and len(str(e.get("t", ""))) <= 280 and not re.search(r"://|www\.", str(e.get("t", "")), re.I) for e in l) for l in pub.values()), "approved visitor notes are short text without links")
check(all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", c.get("date", "")) and isinstance(c.get("text"), str) for c in changelog), "every change-log line has a date and text")
src = os.path.join(ROOT, "site", "src")
css = open(os.path.join(src, "styles.css"), encoding="utf-8").read() + open(os.path.join(src, "space.css"), encoding="utf-8").read()
icons = open(os.path.join(src, "icons.svg"), encoding="utf-8").read()
check(all(re.fullmatch(r"[a-z0-9-]+", j.get("icon", "")) and 'id="i-%s"' % j["icon"] in icons for j in jobs), "every job icon is a plain name that exists in the icon file")
check("fonts.googleapis" not in css and "@import" not in css, "the stylesheet loads nothing from other sites")
check(len(re.findall(r"!important", css)) <= 5, "the stylesheet does not lean on !important")
js = open(os.path.join(src, "app.js"), encoding="utf-8").read() + open(os.path.join(src, "space.js"), encoding="utf-8").read()
check(not re.search(r"\b20\d\d\b", js), "the page code holds no hard-coded year")
dist = os.path.join(ROOT, "site", "dist", "index.html")
# the records, checked the way claude-obsidian's wiki-lint checks notes: a title, no empty section, no dead link, no orphan
api = os.path.join(ROOT, "site", "dist", "api")
if os.path.isdir(os.path.join(api, "p")):
    recs = {s: open(os.path.join(api, "p", s + ".md"), encoding="utf-8").read() if os.path.exists(os.path.join(api, "p", s + ".md")) else "" for s in slugs}
    check(all(recs[s].startswith("# " + n + "\n") for s, n in zip(slugs, names)), "every repository has a record that starts with its name")
    check(all(all(h in r for h in ("What it does: ", "## What people say", "## Security", "## Collected links")) for r in recs.values()), "every record has its four parts")
    check(not any(re.search(r"^## [^\n]*\n+(## |\Z)", r, re.M) for r in recs.values()), "no record has an empty section")
    full = open(os.path.join(ROOT, "site", "dist", "llms-full.txt"), encoding="utf-8").read()
    check(all("(https://github.com/%s)" % n in full for n in names), "no orphan: every repository is in llms-full.txt")
    jobfiles = [open(os.path.join(api, "j", f), encoding="utf-8").read() for f in sorted(os.listdir(os.path.join(api, "j")))]
    linked = [m for t in jobfiles for m in re.findall(r"api/p/([a-z0-9-]+)\.md", t)]
    check(len(jobfiles) == len(jobs) and all(l in recs for l in linked), "no dead link: every record linked from a job file exists (%d links)" % len(linked))
    short = open(os.path.join(ROOT, "site", "dist", "llms.txt"), encoding="utf-8").read().split("\n")
    entries = [l for l in short if l.startswith("- [")]
    check(short[0].startswith("# ") and short[2].startswith("> ") and len(short[2]) < 200 and 10 <= len(entries) <= 30 and all(10 <= len(e.split("): ", 1)[1].split()) <= 30 for e in entries),
          "llms.txt has a title, one quoted line under 200 characters, and 10 to 30 entries of 10 to 30 words")
main_of = [i for j in jobs for i in j["main"]]
check(len(main_of) == len(set(main_of)) == len(cats) - 1 and all(set(j["main"]) <= set(j["cats"]) for j in jobs), "every category but one has exactly one main job")
check(all(j.get("family") and j.get("about") and j.get("icon") for j in jobs) and all(c["blurb"] for c in cats), "every job has a family, a sentence and an icon; every category has a description")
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
