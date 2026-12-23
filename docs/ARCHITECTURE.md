# Architecture

```
data/*.json  --build.py-->  site/dist/index.html (+ llms.txt, feed.json, data/live.json)
     ^
     |-- update.py   (script, no AI)  live facts: reachable, newest version, stars, licence
     |-- skills/*    (AI or person)   judgement: descriptions, verdicts, security results
verify.py guards every publish.
```

## Data files
- `projects.json` one entry per project: repo, cat, stars, created, what; optional example, pick, company, lab, country, field, lang, classic, caution, src.
- `categories.json`, `jobs.json` how projects are grouped for visitors.
- `verdicts.json` what people say: level 1 to 5, label, text, sources.
- `security.json` light-check results: result, full version id, date, note, unread, packages.
- `live.json` written only by `update.py`. `changelog.json` plain dated facts.
- `studied_repos.json` what was learned from which repo.

## The website
One HTML file, plain JavaScript, no framework and no build tools beyond `build.py`. Data is embedded as JSON, so the page works from any static host or as a single file.
Two homes:
- **On Claude** (the artifact): shared experiences and fresh live facts come from the page's shared store; "ask Claude" suggests projects.
- **On a normal web host**: the page re-reads `data/live.json` on load and offers "Check now", a direct look-up at GitHub for one project.

## Hard dependency rules
- The page never depends on a server of ours. If the store or GitHub is unavailable it still shows the embedded data.
- `update.py` may only write `live.json` and append to `changelog.json`.
- Nothing in `pipeline/` calls an AI.
