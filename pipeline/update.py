#!/usr/bin/env python3
"""Refresh the live facts for every project. No AI, so it is cheap to run often.

With GITHUB_TOKEN set (GitHub Actions sets it): one GraphQL call per 50 projects gives stars,
last push, licence, archived flag, current address and newest commit.
Without a token: `git ls-remote` gives the newest commit and whether the project answers.

It only rewrites data/live.json and appends plain facts to data/changelog.json.
It never changes verdicts or security results: those need judgement (see skills/).
Usage: python3 pipeline/update.py [--limit N]
"""
import json, os, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda n: os.path.join(ROOT, "data", n + ".json")
load = lambda n: json.load(open(P(n), encoding="utf-8"))

def via_git(repo):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    for attempt in range(2):
        try:
            r = subprocess.run(["git", "ls-remote", "https://github.com/" + repo, "HEAD"], capture_output=True, text=True, env=env, timeout=40)
            if r.returncode == 0 and r.stdout:
                return repo, {"head": r.stdout.split()[0][:10]}
        except Exception:
            pass
        time.sleep(2)
    return repo, {"gone": True}

def via_api(repos, token):
    out = {}
    for start in range(0, len(repos), 50):
        chunk = repos[start:start + 50]
        parts = []
        for i, repo in enumerate(chunk):
            owner, name = repo.split("/", 1)
            parts.append('r%d: repository(owner: %s, name: %s) { nameWithOwner stargazerCount pushedAt isArchived licenseInfo { spdxId } defaultBranchRef { target { oid } } latestRelease { tagName publishedAt url } }'
                         % (i, json.dumps(owner), json.dumps(name)))
        body = json.dumps({"query": "query {\n" + "\n".join(parts) + "\n}"}).encode()
        req = urllib.request.Request("https://api.github.com/graphql", data=body,
                                     headers={"Authorization": "bearer " + token, "User-Agent": "github-atlas-updater"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = (json.load(resp).get("data") or {})
        for i, repo in enumerate(chunk):
            r = data.get("r%d" % i)
            if not r:
                out[repo] = {"gone": True}
                continue
            e = {"stars": r["stargazerCount"], "pushed": (r["pushedAt"] or "")[:10]}
            if r.get("defaultBranchRef") and r["defaultBranchRef"].get("target"):
                e["head"] = r["defaultBranchRef"]["target"]["oid"][:10]
            if r["isArchived"]:
                e["archived"] = True
            if r.get("licenseInfo") and r["licenseInfo"].get("spdxId"):
                e["licence"] = r["licenseInfo"]["spdxId"]
            if r.get("latestRelease"):
                e["release"] = {"tag": r["latestRelease"]["tagName"], "date": (r["latestRelease"]["publishedAt"] or "")[:10], "url": r["latestRelease"]["url"]}
            if r["nameWithOwner"].lower() != repo.lower():
                e["renamed"] = r["nameWithOwner"]
            out[repo] = e
    return out

def main():
    repos = [p["repo"] for p in load("projects")]
    if "--limit" in sys.argv:
        repos = repos[:int(sys.argv[sys.argv.index("--limit") + 1])]
    old = load("live"); security = load("security"); log = load("changelog")
    token = os.environ.get("GITHUB_TOKEN")
    new = None
    if token:
        try:
            new = via_api(repos, token); mode = "api"
        except Exception as e:  # a bad or missing token must not stop the update
            print("GitHub API did not accept the request (%s); falling back to git" % e)
    if new is None:
        with ThreadPoolExecutor(6) as ex:
            new = dict(ex.map(via_git, repos))
        mode = "git"
    # safety: a network failure must not mark the whole catalogue as gone
    gone = [r for r, v in new.items() if v.get("gone")]
    if len(gone) > max(5, len(repos) // 10):
        print("too many unreachable projects (%d): looks like a network problem, keeping the old data" % len(gone)); sys.exit(1)
    today = time.strftime("%Y-%m-%d", time.gmtime())
    def note(text):
        if not any(c["text"] == text for c in log):
            log.insert(0, {"date": today, "text": text})
    for repo, v in new.items():
        before = old["repos"].get(repo, {})
        if v.get("gone") and before.get("miss"):
            note("%s no longer answers on GitHub. It may be private, renamed or removed." % repo)
        if v.get("release") and before.get("release") and v["release"]["tag"] != before["release"]["tag"]:
            note("%s released %s." % (repo, v["release"]["tag"]))
        if v.get("renamed") and not before.get("renamed"):
            note("%s moved to %s." % (repo, v["renamed"]))
        s = security.get(repo)
        if s and v.get("head") and not s["sha"].startswith(v["head"]) and (not before.get("head") or s["sha"].startswith(before["head"])):
            note("%s changed after its security check. The newer code is not checked." % repo)
    # one failed answer can be a network hiccup: call a project gone only after two failed runs in a row
    for repo, v in list(new.items()):
        before = old["repos"].get(repo, {})
        if v.get("gone") and not before.get("gone") and not before.get("miss"):
            new[repo] = dict(before, miss=1)
    merged = dict(old["repos"]); merged.update(new)
    json.dump({"checked": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "mode": mode, "repos": merged}, open(P("live"), "w", encoding="utf-8"), indent=1)
    json.dump(log[:200], open(P("changelog"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("updated %d projects by %s; unreachable: %s" % (len(new), mode, gone))

if __name__ == "__main__":
    main()
