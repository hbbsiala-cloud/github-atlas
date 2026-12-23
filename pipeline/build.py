#!/usr/bin/env python3
"""Build the website from the data files. No network, no AI. Usage: python3 pipeline/build.py"""
import hashlib, html as htmllib, json, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from colour import category_shades
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json"), encoding="utf-8"))

def main():
    data = {k: D(k) for k in ("projects", "verdicts", "security", "jobs", "live", "changelog", "content", "test_sheets")}
    cats = D("categories")
    shades = category_shades(cats)   # each category colour as shown on the dark page and on the light page
    kcss = ":root{%s}\n:root[data-theme=light]{%s}\n" % (";".join("--k%d:%s" % (c["id"], s["dk"]) for c, s in zip(cats, shades)), ";".join("--k%d:%s" % (c["id"], s["lt"]) for c, s in zip(cats, shades)))
    assert all(c["id"] == i for i, c in enumerate(cats)), "category ids must match their position"
    page = {"cats": cats, "jobs": data["jobs"], "projects": data["projects"], "say": data["verdicts"],
            "sec": data["security"], "live": data["live"], "changelog": data["changelog"],
            "content": data["content"], "sheets": data["test_sheets"],
            "site": D("site"), "quality": D("quality"), "studied": D("studied_repos"), "pub": D("experiences"), "reviews": D("reviews"),
            "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    blob = json.dumps(page, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    # the page is written as four source files and published as one
    src = lambda n: open(os.path.join(ROOT, "site", "src", n), encoding="utf-8").read()
    html = src("index.html")
    app = src("app.js")
    assert app.count("/*SPACE*/") == 1, "app.js must contain the place for the map code exactly once"
    parts = (("/*CSS*/", src("styles.css") + "\n" + src("space.css") + "\n" + kcss), ("<!--ICONS-->", src("icons.svg")), ("/*JS*/", app.replace("/*SPACE*/", src("space.js"))))
    for marker, part in parts:
        assert html.count(marker) == 1, "index.html must contain %s exactly once" % marker
        assert "</script" not in part.lower() and "</style" not in part.lower() and "/*DATA*/" not in part, marker + " part must not close a tag or hold the data marker"
        html = html.replace(marker, part)
    # the same content as plain HTML, for readers without JavaScript and for search tools; the page code replaces it
    e = htmllib.escape; count = lambda ids: sum(1 for p in data["projects"] if p["cat"] in ids)
    static = ['<h2 id="h-space">AI on GitHub, in one place</h2>', '<p class="lead">%d repositories, sorted by job and by category.</p>' % len(data["projects"])]
    for j in data["jobs"]:
        static.append('<h3>%s (%d repositories)</h3><p>%s</p><ul>%s</ul>' % (e(j["name"]), count(j["cats"]), e(j["about"]),
                      "".join("<li>%s: %s (%d)</li>" % (e(cats[i]["name"]), e(cats[i]["blurb"]), count([i])) for i in j["main"])))
    static.append('<p>Every repository as plain text: <a href="llms-full.txt">llms-full.txt</a>. A short guide for AI tools: <a href="llms.txt">llms.txt</a>.</p>')
    assert html.count("<!--STATIC-->") == 1 and html.count("{N}") == 1
    html = html.replace("<!--STATIC-->", "\n".join(static)).replace("{N}", str(len(data["projects"])))
    desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1); title = re.search(r"<title>(.*?)</title>", html).group(1)
    assert 135 <= len(desc) <= 155 and 40 <= len(title) <= 55, "title %d and description %d characters (seo-skills: 40 to 55 and 135 to 155)" % (len(title), len(desc))
    assert html.count("/*DATA*/") == 1, "page must contain the data marker exactly once"
    dist = os.path.join(ROOT, "site", "dist")
    os.makedirs(os.path.join(dist, "data"), exist_ok=True)
    site = D("site")
    head = ('<link rel="canonical" href="%s">\n<meta property="og:title" content="Center of Gravity">\n<meta property="og:type" content="website">\n<meta property="og:url" content="%s">\n'
            '<meta property="og:description" content="AI repositories from GitHub, sorted by job and by category, with what people say and a light security check.">\n<meta name="description"') % (site["url"], site["url"])
    html = html.replace('<meta name="description"', head, 1)
    open(os.path.join(dist, "index.html"), "w", encoding="utf-8").write(html.replace("/*DATA*/", blob))
    open(os.path.join(dist, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s</loc><lastmod>%s</lastmod></url></urlset>\n' % (site["url"], time.strftime("%Y-%m-%d", time.gmtime())))
    for folder in ("img", "fonts"):
        if os.path.isdir(os.path.join(ROOT, "site", folder)):
            shutil.copytree(os.path.join(ROOT, "site", folder), os.path.join(dist, folder), dirs_exist_ok=True)
    notices = os.path.join(ROOT, "NOTICE.md")
    if os.path.exists(notices):
        shutil.copy(notices, os.path.join(dist, "NOTICE.md"))
    shutil.copy(os.path.join(ROOT, "data", "live.json"), os.path.join(dist, "data", "live.json"))
    # llms.txt: a plain map of the site for AI search tools (idea from geo-seo-claude)
    lines = ["# Center of Gravity", "", "> AI repositories from GitHub, sorted by job and by category, with what people say and light security-check results.", "",
             "A pass in the security check means no obvious warning signs in one version. It is not proof of safety.", "", "## Projects", ""]
    for p in sorted(data["projects"], key=lambda p: -p["stars"]):
        v = data["verdicts"].get(p["repo"]); s = data["security"].get(p["repo"])
        extra = "; ".join(x for x in (v and "people say: " + v["label"], s and "security: " + ("passed light check" if s["result"] == "passed" else "on hold")) if x)
        lines.append("- [%s](https://github.com/%s): %s (%s)%s" % (p["repo"], p["repo"], p["what"], cats[p["cat"]]["name"], " [" + extra + "]" if extra else ""))
    open(os.path.join(dist, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    # llms.txt itself stays short (geo-seo-claude: a title, one quoted line, then sections of "- [Title](full address): 10 to 30 words")
    base = site["url"]; jslug = lambda n: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", n.lower()))
    inside = lambda ids: [p for p in data["projects"] if p["cat"] in ids]
    short = ["# Center of Gravity", "", "> %d AI repositories from GitHub, sorted by job and by category, each with a plain description, what people say and a light security check." % len(data["projects"]), "",
             "A pass in the security check means no obvious warning signs in one version. It is not proof of safety.", "", "## Jobs", ""]
    os.makedirs(os.path.join(dist, "api", "j"), exist_ok=True)
    for j in data["jobs"]:
        short.append("- [%s](%sapi/j/%s.md): %s Lists the %d repositories in its %d main categories, with a link to each record." % (j["name"], base, jslug(j["name"]), j["about"], len(inside(j["main"])), len(j["main"])))
        page_md = ["# " + j["name"], "", j["about"], "", "Part of Center of Gravity (%s). Each repository below links to its record." % base]
        for i in j["main"]:
            page_md += ["", "## %s (%d)" % (cats[i]["name"], len(inside([i]))), cats[i]["blurb"] + ".", ""]
            page_md += ["- [%s](%sapi/p/%s.md): %s" % (p["repo"], base, jslug(p["repo"]), p["what"]) for p in sorted(inside([i]), key=lambda p: -p["stars"])]
        also = [cats[i]["name"] for i in j["cats"] if i not in j["main"]]
        if also: page_md += ["", "## Also useful for this job", ", ".join(also) + ". These categories are listed under their own main job."]
        open(os.path.join(dist, "api", "j", jslug(j["name"]) + ".md"), "w", encoding="utf-8").write("\n".join(page_md) + "\n")
    short += ["", "## Everything", "",
              "- [All repositories in one file](%sllms-full.txt): every repository with its category, a one-line description, what people say and the result of the light security check." % base,
              "- [All repositories as data](%sapi/projects.json): the same list as JSON, with stars, creation date and the address of each repository's own record file." % base,
              "- [The map](%s): the page for people, where you enter a job, then a category, then a repository." % base]
    open(os.path.join(dist, "llms.txt"), "w", encoding="utf-8").write("\n".join(short) + "\n")
    feed = {"version": "https://jsonfeed.org/version/1.1", "title": "Center of Gravity: what changed",
            "items": [{"id": hashlib.sha1((c["date"] + c["text"]).encode()).hexdigest()[:16], "date_published": c["date"] + "T00:00:00Z", "content_text": c["text"]} for c in data["changelog"]]}
    json.dump(feed, open(os.path.join(dist, "feed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(dist, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % D("site")["url"])
    # Data for AI tools: one file for everything, and one brief per project (JSON and plain text)
    api = os.path.join(dist, "api", "p"); os.makedirs(api, exist_ok=True)
    slug = lambda r: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", r.lower()))
    index = []
    for p in data["projects"]:
        v = data["verdicts"].get(p["repo"]); s = data["security"].get(p["repo"]); l = data["live"]["repos"].get(p["repo"], {})
        links = [x for x in data["content"].get(p["repo"], []) if not x.get("auto")]  # auto-found videos stay out of everything handed to AI
        state = "not reachable" if l.get("gone") else "not checked" if not s else "on hold" if s["result"] == "hold" else \
                "passed light check, newer code not checked" if l.get("head") and not s["sha"].startswith(l["head"]) else "passed light check"
        rec = {"repo": p["repo"], "url": "https://github.com/" + p["repo"], "category": cats[p["cat"]]["name"], "what": p["what"],
               "stars": l.get("stars", p["stars"]), "forks": l.get("forks"), "language": l.get("lang") or p.get("lang"), "licence": l.get("licence"),
               "last_push": l.get("pushed"), "created": p["created"], "caution": p.get("caution"),
               "people_say": v and {"label": v["label"], "text": v["text"], "sources": v["sources"]},
               "security": {"state": state, "version_checked": s and s["sha"], "date": s and s["date"], "note": s and s["note"],
                            "not_read": s and s["unread"], "packages": s and s["packages"],
                            "meaning": "A light check of one version. Not proof of safety."},
               "links": links, "live": {k: ({f: x for f, x in v.items() if f != "name"} if k == "release" and isinstance(v, dict) else v) for k, v in l.items() if k not in ("desc", "topics")}, "facts_checked": data["live"]["checked"]}
        json.dump(rec, open(os.path.join(api, slug(p["repo"]) + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        md = ["# " + p["repo"], rec["url"], "", "What it does: " + p["what"], "Category: %s. Stars: %s. Created: %s." % (rec["category"], rec["stars"], p["created"] or "unknown")]
        if p.get("caution"): md.append("Caution: %s." % p["caution"])
        md += ["", "## What people say", (v["label"] + ": " + v["text"]) if v else "Not searched yet."] + ["- %s: %s" % (x["name"], x["url"]) for x in (v["sources"] if v else [])]
        md += ["", "## Security (a light check of one version, not proof of safety)", state.capitalize() + "."]
        if s: md.append("Version checked: %s (%s). %s%s Outside packages: %s" % (s["sha"], s["date"], s["note"], " Not read: " + s["unread"] if s["unread"] else "", s["packages"]))
        md += ["", "## Collected links"] + (["- [%s] %s: %s%s" % (x["kind"], x["about"] or x["where"], x["url"], " (" + x["depth"] + ")" if x["depth"] else "") for x in links] or ["None yet."])
        md += ["", "Source: Center of Gravity. Live facts checked %s." % data["live"]["checked"]]
        open(os.path.join(api, slug(p["repo"]) + ".md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
        index.append({k: rec[k] for k in ("repo", "url", "category", "what", "stars", "created")} | {"people_say": v and v["label"], "security": state, "links": len(links), "brief": "api/p/%s.md" % slug(p["repo"])})
    json.dump({"facts_checked": data["live"]["checked"], "note": "A passed security check is a light check of one version, not proof of safety.", "projects": index},
              open(os.path.join(dist, "api", "projects.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("built %d projects, page %d KB" % (len(data["projects"]), os.path.getsize(os.path.join(dist, "index.html")) // 1024))

if __name__ == "__main__":
    main()
