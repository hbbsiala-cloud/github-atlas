#!/usr/bin/env python3
"""Find YouTube videos about projects that have none listed. No AI.

Needs YOUTUBE_API_KEY (a repository secret). Google allows 100 searches a day by default,
so each run handles the most-starred projects still without videos, up to --limit (default 90).
A video is kept only when its TITLE names the project as a whole word, and, for short or
everyday names, when the maker's name or the full owner/name also appears. Nobody has watched
these videos: each is stored with "auto": true, shown on the site with that warning, and kept
out of everything the site hands to AI assistants (briefs, llms.txt, the MCP server).
We store a link and the video's title; we never copy the video or its transcript.
Usage: python3 pipeline/collect_youtube.py [--limit N]
"""
import json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda n: os.path.join(ROOT, "data", n + ".json")

def plain(text, limit):
    """One line of visible text: no control, invisible or direction-changing characters."""
    return " ".join("".join(" " if ch in "\r\n\t" else ch for ch in str(text) if ch in "\r\n\t" or unicodedata.category(ch)[0] != "C").split())[:limit]

def names_project(title, description, owner, name):
    """True when the video is plausibly about this project, not just a video that happens to use the word."""
    title_l, text = title.lower(), (title + " " + description).lower()
    if not re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(name.lower()), title_l):
        return False
    distinctive = len(name) >= 8 or bool(re.search(r"[\d_.-]", name))
    owner_in_title = bool(re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(owner.lower()), title_l))
    return distinctive or owner_in_title or (owner + "/" + name).lower() in text

def main():
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        print("no YOUTUBE_API_KEY: nothing done"); return
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 90
    projects = json.load(open(P("projects"), encoding="utf-8")); content = json.load(open(P("content"), encoding="utf-8"))
    tried_path = P("content_tried"); tried = json.load(open(tried_path)) if os.path.exists(tried_path) else {}
    todo = [p for p in sorted(projects, key=lambda p: -p["stars"])
            if not any(c["kind"] == "video" for c in content.get(p["repo"], [])) and p["repo"] not in tried][:limit]
    added = 0
    for p in todo:
        owner, name = p["repo"].split("/", 1)
        q = urllib.parse.urlencode({"part": "snippet", "type": "video", "maxResults": 8, "q": '"%s" github' % name, "key": key})
        try:
            with urllib.request.urlopen("https://www.googleapis.com/youtube/v3/search?" + q, timeout=30) as r:
                items = json.load(r).get("items", [])
        except Exception as e:
            print("stopped at %s: %s" % (p["repo"], str(e)[:80])); break  # most likely the daily quota
        tried[p["repo"]] = time.strftime("%Y-%m-%d", time.gmtime())
        keep = []
        for it in items:
            s = it.get("snippet", {}); vid = it.get("id", {}).get("videoId")
            if vid and re.fullmatch(r"[\w-]{11}", vid) and names_project(s.get("title", ""), s.get("description", ""), owner, name):
                keep.append({"kind": "video", "where": "YouTube", "about": plain(s.get("title", ""), 140), "url": "https://www.youtube.com/watch?v=" + vid,
                             "depth": "Found automatically; not watched by us", "date": s.get("publishedAt", "")[:10],
                             "channel": plain(s.get("channelTitle", ""), 80), "auto": True})
        if keep:
            content[p["repo"]] = keep[:6] + content.get(p["repo"], []); added += len(keep[:6])
    json.dump(content, open(P("content"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(tried, open(tried_path, "w"), indent=1)
    print("searched %d projects, added %d videos" % (len(tried), added))

if __name__ == "__main__":
    main()
