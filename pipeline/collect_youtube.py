#!/usr/bin/env python3
"""Find YouTube videos about projects that have none listed. No AI.

Needs YOUTUBE_API_KEY (a repository secret). Google allows 100 searches a day by default,
so each run handles the most-starred projects still without videos, up to --limit (default 90).
Only videos whose title or description names the project are kept. We store a link and the
video's title; we never copy the video or its transcript.
Usage: python3 pipeline/collect_youtube.py [--limit N]
"""
import json, os, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda n: os.path.join(ROOT, "data", n + ".json")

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
            text = (s.get("title", "") + " " + s.get("description", "")).lower()
            if vid and (name.lower() in text) and (len(name) > 5 or owner.lower() in text or p["repo"].lower() in text):
                keep.append({"kind": "video", "where": "YouTube", "about": s.get("title", "")[:140], "url": "https://www.youtube.com/watch?v=" + vid,
                             "depth": "Found automatically; not watched by us", "date": s.get("publishedAt", "")[:10], "channel": s.get("channelTitle", "")[:80]})
        if keep:
            content[p["repo"]] = keep[:6] + content.get(p["repo"], []); added += len(keep[:6])
    json.dump(content, open(P("content"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(tried, open(tried_path, "w"), indent=1)
    print("searched %d projects, added %d videos" % (len(tried), added))

if __name__ == "__main__":
    main()
