"""Offline tests for the updater, with made-up GitHub answers. No network. Run: python3 tests/test_update.py"""
import sys, json, importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location("u", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))), "pipeline", "update.py")); u = importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
fails = []
def ok(c, w):
    print(("PASS  " if c else "FAIL  ") + w)
    if not c: fails.append(w)
R = lambda **k: dict({"id": "ID1", "nameWithOwner": "a/b", "stargazerCount": 5, "forkCount": 1, "pushedAt": "2026-12-01T00:00:00Z", "isArchived": False}, **k)
# 1 normal + NOT_FOUND
u.graphql = lambda q, t: ({"r0": R(), "r1": None}, [{"type": "NOT_FOUND", "path": ["r1"]}])
ids = {}; out = u.via_api(["a/b", "c/d"], "t", ids)
ok(out["a/b"]["stars"] == 5 and out["c/d"] == {"gone": True} and ids == {"a/b": "ID1"}, "normal answer and a real NOT_FOUND")
# 2 null without error => raise
u.graphql = lambda q, t: ({"r0": R(), "r1": None}, [])
try: u.via_api(["a/b", "c/d"], "t", {}); ok(False, "null without NOT_FOUND raises")
except u.ApiError: ok(True, "null without NOT_FOUND raises")
# 3 other error => raise
u.graphql = lambda q, t: ({"r0": R()}, [{"type": "RATE_LIMITED", "message": "x"}])
try: u.via_api(["a/b"], "t", {}); ok(False, "rate-limit error raises")
except u.ApiError: ok(True, "rate-limit error raises")
# 4 id changed => replaced
u.graphql = lambda q, t: ({"r0": R(id="OTHER")}, [])
ok(u.via_api(["a/b"], "t", {"a/b": "ID1"})["a/b"] == {"gone": True, "replaced": True}, "same name, different repository is not trusted")
# a blocked repository: keep its old facts, do not fall back, do not call it gone
u.graphql = lambda q, t: ({"r0": R(), "r1": None}, [{"type": "FORBIDDEN", "path": ["r1"]}])
out = u.via_api(["a/b", "c/d"], "t", {})
ok("a/b" in out and "c/d" not in out, "an error about one repository leaves that one untouched")
ok(u.merge({"gone": True, "replaced": True}, {"head": "x"}, "git") == {"gone": True, "replaced": True}, "git mode cannot un-replace a repository")
ok(u.merge({"stars": 9, "miss": 1}, {"gone": True}, "api") == {"stars": 9, "gone": True}, "a gone repository keeps its last known facts")
ok(u.entry(R(latestRelease={"tagName": "v1", "publishedAt": "2026-12-01T00:00:00Z", "url": "https://x/" + "a" * 400}), "a/b")["release"]["url"] == "", "an over-long release link is dropped")
c2 = u.clean("try evil.de and evil.example/x or ftp://evil.host/x but keep app.js and Node.js\u3164", 280, strict=True)
ok("evil" not in c2 and "app.js" in c2 and "Node.js" in c2 and "\u3164" not in c2, "strict cleaning drops address-shaped words, keeps file names: %r" % c2)
ok(u.clean("built with socket.io and fast.ai", 200) == "built with socket.io and fast.ai", "descriptions keep product names")
import time as _t; _s = _t.time(); u.clean("a-" * 16000, 280, strict=True); ok(_t.time() - _s < 2, "cleaning a huge text is quick")
# 5 merge in git mode keeps facts
ok(u.merge({"stars": 9, "licence": "MIT", "head": "old", "miss": 1}, {"head": "new"}, "git") == {"stars": 9, "licence": "MIT", "head": "new"}, "git mode keeps stars and licence")
ok(u.merge({"stars": 9}, {"stars": 10}, "api") == {"stars": 10}, "api mode replaces")
# 6 clean
c = u.clean("see HTTPS://evil.example/x and www.bad.io or spam.com/now \u202e\u200bhi\nthere", 280, strict=True)
ok("evil" not in c and "bad.io" not in c and "spam.com" not in c and "\u202e" not in c and c.endswith("hi there"), "links, bare addresses and hidden characters removed: %r" % c)
# 7 notes
def issue(title="Experience: a/b", body="Result (keep one): worked\nCompared with my old way (keep one): better\n\nWhat I tried and what happened (up to 280 characters):\nGood tool", edited=None, labelled="2026-12-02T00:00:00Z", renamed=None):
    ev = [{"__typename": "LabeledEvent", "createdAt": labelled, "label": {"name": "approved"}}] if labelled else []
    if renamed: ev.append({"__typename": "RenamedTitleEvent", "createdAt": renamed})
    return {"number": 1, "title": title, "body": body, "createdAt": "2026-12-01T00:00:00Z", "lastEditedAt": edited, "timelineItems": {"nodes": ev}}
k = {"a/b"}
ok(u.parse_notes([issue()], k) == {"a-b": [{"r": "worked", "t": "Good tool", "at": "2026-12-01", "via": "github", "n": 1, "cmp": "better"}]}, "approved, untouched note is shown")
ok(u.parse_notes([issue(edited="2026-12-03T00:00:00Z")], k) == {}, "note edited after approval is dropped")
ok(u.parse_notes([issue(edited="2026-12-01T12:00:00Z")], k) != {}, "note edited before approval is kept")
ok(u.parse_notes([issue(renamed="2026-12-03T00:00:00Z")], k) == {}, "title changed after approval is dropped")
ok(u.parse_notes([issue(labelled=None)], k) == {}, "no approval time means not shown")
ok(u.parse_notes([issue(title="Experience: x/y")], k) == {}, "unknown project is ignored")
sys.exit(1 if fails else 0)
