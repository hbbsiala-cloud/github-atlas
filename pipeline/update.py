#!/usr/bin/env python3
"""Refresh the live facts for every project. No AI, so it is cheap to run often.

With GITHUB_TOKEN set (GitHub Actions sets it): one GraphQL call per 50 projects gives stars, forks,
main language, topics, last push, licence, archived flag, current address, newest commit and latest release.
Without a token: `git ls-remote` gives the newest commit and whether the project answers; every other
fact is kept from the last good run.

It rewrites data/live.json, data/ids.json and data/experiences.json and appends plain facts to
data/changelog.json. It never changes verdicts or security results: those need judgement (see skills/).
Usage: python3 pipeline/update.py [--limit N]
"""
import json, os, re, subprocess, sys, time, unicodedata, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda n: os.path.join(ROOT, "data", n + ".json")
load = lambda n: json.load(open(P(n), encoding="utf-8"))
FLAGS = ("gone", "miss", "replaced")
REPO_FIELDS = ("id nameWithOwner description stargazerCount forkCount pushedAt isArchived primaryLanguage { name } "
               "repositoryTopics(first: 6) { nodes { topic { name } } } licenseInfo { spdxId } "
               "defaultBranchRef { target { oid } } latestRelease { name tagName publishedAt url }")


class ApiError(Exception):
    pass


def graphql(query, token):
    """Send one query. Returns (data, errors). Raises ApiError when the answer cannot be trusted."""
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"Authorization": "bearer " + token, "User-Agent": "github-atlas-updater"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        answer = json.load(resp)
    if not isinstance(answer.get("data"), dict):
        raise ApiError("no data in the answer: %s" % json.dumps(answer.get("errors") or answer)[:300])
    return answer["data"], answer.get("errors") or []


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


def entry(r, repo):
    """Turn one repository answer into the facts we keep."""
    e = {"stars": r["stargazerCount"], "forks": r.get("forkCount") or 0, "pushed": (r.get("pushedAt") or "")[:10]}
    if (r.get("defaultBranchRef") or {}).get("target"):
        e["head"] = r["defaultBranchRef"]["target"]["oid"][:10]
    if r.get("isArchived"):
        e["archived"] = True
    if (r.get("primaryLanguage") or {}).get("name"):
        e["lang"] = r["primaryLanguage"]["name"][:30]
    if r.get("description"):
        e["desc"] = clean(r["description"], 200)   # the owner's own words: shown as text on the page, never handed to AI
    topics = [n["topic"]["name"][:40] for n in ((r.get("repositoryTopics") or {}).get("nodes") or []) if n and n.get("topic")]
    if topics:
        e["topics"] = topics
    if (r.get("licenseInfo") or {}).get("spdxId"):
        e["licence"] = r["licenseInfo"]["spdxId"]
    rel = r.get("latestRelease")
    if rel and rel.get("tagName"):
        url = rel.get("url") or ""
        e["release"] = {"tag": clean(rel["tagName"], 60), "name": clean(rel.get("name") or "", 80), "date": (rel.get("publishedAt") or "")[:10],
                        "url": url if okurl(url) else ""}
    if r["nameWithOwner"].lower() != repo.lower():
        e["renamed"] = r["nameWithOwner"]
    return e


def via_api(repos, token, ids):
    """Facts for every project. A project is 'gone' only when GitHub says NOT_FOUND for it.
    Any other error means the answer is not trustworthy, and the whole run falls back."""
    out = {}
    for start in range(0, len(repos), 50):
        chunk = repos[start:start + 50]
        parts = ["r%d: repository(owner: %s, name: %s) { %s }" % ((i,) + tuple(json.dumps(x) for x in repo.split("/", 1)) + (REPO_FIELDS,))
                 for i, repo in enumerate(chunk)]
        data, errors = graphql("query {\n" + "\n".join(parts) + "\n}", token)
        missing, unclear = set(), set()
        for err in errors:
            path = err.get("path") or []
            if len(path) >= 1 and re.fullmatch(r"r\d+", str(path[0])):
                # an error about one repository: NOT_FOUND means gone; anything else (blocked, unavailable)
                # means "we do not know", so that repository keeps its old facts and the run goes on
                (missing if err.get("type") == "NOT_FOUND" and len(path) == 1 else unclear).add(path[0])
            else:
                raise ApiError("GitHub reported: %s" % json.dumps(err)[:300])
        for i, repo in enumerate(chunk):
            key = "r%d" % i
            r = data.get(key)
            if key in unclear:
                continue
            if r is None:
                if key not in missing:
                    raise ApiError("no answer for %s and no NOT_FOUND error" % repo)
                out[repo] = {"gone": True}
                continue
            # the address must still point at the same repository we listed, not a new one with the same name
            if ids.get(repo) and r.get("id") and ids[repo] != r["id"]:
                out[repo] = {"gone": True, "replaced": True}
                continue
            if r.get("id"):
                ids.setdefault(repo, r["id"])
            out[repo] = entry(r, repo)
    return out


okurl = lambda u: isinstance(u, str) and u.startswith("https://") and len(u) <= 300 and not re.search(r"[\s<>\"']", u)
BLANKS = "\u115f\u1160\u3164\uffa0\u2800"   # letters that draw as empty space
FILE_ENDINGS = "js|ts|py|md|rs|go|sh|json|yml|yaml|toml|txt|css|html|cpp|java|rb|php"


def clean(text, limit, strict=False):
    """Plain text only: no links, no invisible or direction-changing characters.
    strict (visitor notes): also drops anything shaped like a web address, such as name.tld or name.tld/page.
    The text is shown as text, never as a link; this only keeps spam addresses off the page."""
    text = str(text)[:4000]
    text = "".join(" " if ch in "\r\n\t" or ch in BLANKS else ch for ch in text if ch in "\r\n\t" or unicodedata.category(ch)[0] != "C")
    text = re.sub(r"(?i)(?:[a-z][a-z0-9+.-]{1,12}://|www\.)\S+", "", text)
    if strict:
        text = re.sub(r"(?i)\b[\w-]+(?:\.[\w-]+)*\.(?!(?:%s)\b)[a-z]{2,}\b(?:/\S*)?" % FILE_ENDINGS, "", text)
    return " ".join(text.split())[:limit]


def experiences(token, known):
    """Visitor notes from the public site: open issues titled "Experience: owner/name" carrying the label "approved".
    A note counts only while it is unchanged since the label was added: if its author edits the text or the
    title afterwards, it disappears until the owner removes and re-adds the label.
    Returns None when the answer cannot be trusted, so the saved notes are kept."""
    ours = os.environ.get("GITHUB_REPOSITORY")
    if not ours or "/" not in ours:
        return None
    owner, name = ours.split("/", 1)
    q = ('query { repository(owner: %s, name: %s) { issues(first: 100, states: [OPEN], labels: ["approved"], orderBy: {field: CREATED_AT, direction: DESC}) '
         '{ nodes { number title body createdAt lastEditedAt timelineItems(last: 40, itemTypes: [LABELED_EVENT, RENAMED_TITLE_EVENT]) '
         '{ nodes { __typename ... on LabeledEvent { createdAt label { name } } ... on RenamedTitleEvent { createdAt } } } } } } }') % (json.dumps(owner), json.dumps(name))
    data, errors = graphql(q, token)
    if errors or not data.get("repository"):
        raise ApiError("visitor notes: %s" % json.dumps(errors)[:300])
    return parse_notes(data["repository"]["issues"]["nodes"] or [], known)


def parse_notes(nodes, known):
    slug = lambda s: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s.lower()))
    def one(line, options):
        hit = [o for o in options if re.search(r"\b%s\b" % o, line, re.I)]
        return hit[0] if len(hit) == 1 else ""
    out = {}
    for n in nodes:
        m = re.match(r"\s*Experience:\s*([\w.-]+/[\w.-]+)\s*$", n.get("title") or "")
        if not m or m.group(1) not in known:
            continue
        events = ((n.get("timelineItems") or {}).get("nodes")) or []
        approved = max([e["createdAt"] for e in events if e.get("__typename") == "LabeledEvent" and (e.get("label") or {}).get("name") == "approved"], default="")
        renamed = max([e["createdAt"] for e in events if e.get("__typename") == "RenamedTitleEvent"], default="")
        if not approved or (n.get("lastEditedAt") or "") > approved or renamed > approved:
            continue  # changed after approval, or we cannot tell when it was approved
        body = n.get("body") or ""
        res = re.search(r"^Result[^\n:]*:(.*)$", body, re.M); cmp_ = re.search(r"^Compared[^\n:]*:(.*)$", body, re.M)
        text = clean(body.split("characters):", 1)[1] if "characters):" in body else "", 280, strict=True)
        e = {"r": one(res.group(1), ["worked", "partly", "failed"]) if res else "", "t": text, "at": (n.get("createdAt") or "")[:10], "via": "github", "n": n.get("number")}
        c = one(cmp_.group(1), ["better", "same", "worse"]) if cmp_ else ""
        if c: e["cmp"] = c
        if e["r"] or e["t"]:
            out.setdefault(slug(m.group(1)), []).append(e)
    return out


def merge(before, now, mode):
    """Join one project's old and new facts. Git mode knows only the newest commit, so it keeps the rest."""
    if mode == "git" and before.get("replaced"):
        return before          # git cannot tell a re-registered name from the original: keep it marked
    kept = {k: v for k, v in before.items() if k not in FLAGS}
    if now.get("gone"):
        return dict(kept, **now)   # keep the last known facts beside the flag
    return dict(kept, **now) if mode == "git" else now


def main():
    repos = [p["repo"] for p in load("projects")]
    if "--limit" in sys.argv:
        repos = repos[:int(sys.argv[sys.argv.index("--limit") + 1])]
    old = load("live"); security = load("security"); log = load("changelog")
    ids = load("ids") if os.path.exists(P("ids")) else {}
    token = os.environ.get("GITHUB_TOKEN")
    new = None
    if token:
        try:
            new = via_api(repos, token, ids); mode = "api"
        except Exception as e:  # a bad token or a broken answer must not stop the update or damage the data
            print("GitHub API answer not usable (%s); falling back to git" % str(e)[:300])
    if new is None:
        with ThreadPoolExecutor(6) as ex:
            new = dict(ex.map(via_git, repos))
        mode = "git"
    # safety: a network failure must not mark a large part of the catalogue as gone
    gone = [r for r, v in new.items() if v.get("gone")]
    if len(gone) > max(5, len(repos) // 25):
        print("too many unreachable projects (%d): looks like a network problem, keeping the old data" % len(gone)); sys.exit(1)
    today = time.strftime("%Y-%m-%d", time.gmtime())
    def note(text):
        if not any(c["text"] == text and c["date"] == today for c in log[:60]):
            log.insert(0, {"date": today, "text": text})
    result = {}
    for repo, v in new.items():
        before = old["repos"].get(repo, {})
        if v.get("replaced") and not before.get("replaced"):
            note("%s now points to a different repository than the one we listed. Treat it as not reachable." % repo)
        elif v.get("gone") and before.get("miss") and not before.get("gone"):
            note("%s no longer answers on GitHub. It may be private, renamed or removed." % repo)
        if v.get("release") and before.get("release") and v["release"]["tag"] != before["release"]["tag"]:
            note("%s released %s." % (repo, v["release"]["tag"]))
        if v.get("renamed") and not before.get("renamed"):
            note("%s moved to %s." % (repo, v["renamed"]))
        s = security.get(repo)
        if s and v.get("head") and not s["sha"].startswith(v["head"]) and (not before.get("head") or s["sha"].startswith(before["head"])):
            note("%s changed after its security check. The newer code is not checked." % repo)
        # one failed answer can be a network hiccup: call a project gone only after two failed runs in a row
        if v.get("gone") and not v.get("replaced") and not before.get("gone") and not before.get("miss"):
            result[repo] = dict({k: x for k, x in before.items() if k not in FLAGS}, miss=1)
        else:
            result[repo] = merge(before, v, mode)
    merged = dict(old["repos"]); merged.update(result)
    json.dump({"checked": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "mode": mode, "repos": merged}, open(P("live"), "w", encoding="utf-8"), indent=1)
    json.dump(log[:200], open(P("changelog"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if mode == "api":
        json.dump(ids, open(P("ids"), "w", encoding="utf-8"), indent=0, sort_keys=True)
        try:
            notes = experiences(token, set(repos))
            if notes is not None:
                json.dump(notes, open(P("experiences"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        except Exception as e:
            print("could not read visitor notes, keeping the saved ones: %s" % str(e)[:300])
    print("updated %d projects by %s; unreachable: %s" % (len(new), mode, gone))


if __name__ == "__main__":
    main()
