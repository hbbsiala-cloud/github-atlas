# mvanhorn/last30days-skill
Files read: skills/last30days/SKILL.md (31854 bytes, full), CONFIGURATION.md (190052, only in parts: flags, keys, sources, providers, web search), skills/last30days/references/runtime.md (11558, start), references/research-runbook.md (73241, command section and searches), README.md and references/setup-wizard.md (searched).
There is no SKILL.md at the repository root. NOT RUN.

NOT VERIFIED: the Python code (skills/last30days/scripts/) is not in the local copy. Every host, path and key below is what the documents claim, not what the code was checked to do. The host list may be incomplete.

## Facts asked for

### Commands (`$PY` = Python 3.12+, `$DIR` = skill folder)
- Research: `$PY $DIR/scripts/last30days.py "<topic>" --emit=compact --save-dir="<dir>" --save-suffix=v3`
- With an agent's plan: same, plus `--plan -` and JSON on stdin. Under an agent host, a run with neither `--plan` nor `--auto-resolve` exits 2.
- Source check: `... last30days.py --diagnose` ; health: `... last30days.py doctor [--json]`
- Setup: `... last30days.py setup` (also installs tools); no cookies: `FROM_BROWSER=off ... setup`
- Useful flags: `--quick`, `--deep`, `--days=N`, `--search a,b`, `--no-browser-cookies`, `--preflight`, `--resolve-save-dir`, `--emit=json`

### Programs and languages
- Required: Python 3.12+ (its bootstrap may install one with `uv`, about 28 MB). SKILL metadata also requires `node` (bundled bird-search for X).
- Optional: yt-dlp (YouTube), gh, npx-installed CLIs (digg-pp-cli, arxiv-pp-cli, techmeme-pp-cli, news-rss-pp-cli, yahoo-finance-pp-cli, trustpilot-pp-cli), Playwright/Chromium (Threads), pdftotext, treg CLI, xurl.

### Keys (none is required)
SCRAPECREATORS_API_KEY (main paid one: TikTok, Instagram, backfills), OPENAI_API_KEY, XAI_API_KEY, X_BEARER_TOKEN, AUTH_TOKEN + CT0, XQUIK_API_KEY, GOOGLE_API_KEY/GEMINI_API_KEY, OPENROUTER_API_KEY, PERPLEXITY_API_KEY, BRAVE_API_KEY, EXA_API_KEY, SERPER_API_KEY, PARALLEL_API_KEY, BSKY_HANDLE + BSKY_APP_PASSWORD, TRUTHSOCIAL_TOKEN, THREADS_ACCESS_TOKEN/THREADS_APP_TOKEN, GITHUB_TOKEN, DEEPLINE_API_KEY, TREG_API_KEY, BRIGHTDATA_API_KEY, DATAFORTOK_API_KEY, APIFY_API_TOKEN, FXMACRODATA_API_KEY, LAST30DAYS_API_KEY + LAST30DAYS_API_BASE (remote backend, process environment only).

### Can it work with no keys?
Yes, as documented: Reddit (public), Hacker News, Polymarket, GitHub (rate-limited), and YouTube if yt-dlp is installed; keyless web search (DuckDuckGo, then Startpage) when no host search exists. Without keys and without cookies there is no X; TikTok/Instagram are limited. A host model can supply the plan, so no model key is needed.

### Internet hosts named in the documents
- Default free: www.reddit.com / reddit.com / old.reddit.com, hn.algolia.com, gamma-api.polymarket.com, GitHub (github.com and its API), youtube (via yt-dlp), www.wikidata.org, ppubs.uspto.gov, Stocktwits (host not named).
- Web search: DuckDuckGo, Startpage, search.parallel.ai, Brave, Exa, Serper (hosts not all named), a SearXNG URL you set.
- Models: api.openai.com, api.x.ai, openrouter.ai, api.perplexity.ai, Google Gemini (host not named).
- X: api.x.com, x.com, xquik.com.
- Paid or keyed services: api.scrapecreators.com, code.deepline.com, treg.to, api.datafortok.com, amazon.com, Bright Data (via its CLI).
- Opt-in: dev.to, www.sov2ex.com, www.v2ex.com, api.juejin.cn, api.bilibili.com, m.weibo.cn, www.zhihu.com, api.fxmacrodata.com, api.bsky.app / public.api.bsky.app, truthsocial (not named), threads.com, graph.threads.net, Pinterest and LinkedIn (via providers), www.google.com, Techmeme, arXiv, Digg, Trendshift, DripStack, News RSS (Google and Bing), Yahoo Finance, Trustpilot.
- Publishing only on request: ht-ml.app. Also: company careers sites and job boards (greenhouse, ashbyhq, smartrecruiters, workable, myworkdayjobs, kula.ai) for hiring runs; hooks.slack.com appears in watchlist delivery.

### What it writes to disk
- Briefs `<slug>-raw[-suffix].md` in `~/Documents/Last30Days/` (change with LAST30DAYS_MEMORY_DIR; empty value disables; the bare script saves nothing unless a folder is given).
- `~/.config/last30days/`: .env (keys, mode 600), doctor-cache.json, last-report.json, corpus-cache.json, star-prompt.json, discovery handoff files.
- `~/.local/share/last30days/`: research.db, library.db, briefs/.
- On request: index.html, feed.xml, briefs/, and host hook config files. Claude Code plugin installs add a `Stop` hook that captures briefs.

## Rules to follow (if the builder ever uses it)
1. Run only with the owner's permission; review the bundled scripts first. [Security & Permissions]
2. Use `--no-browser-cookies` and give no keys for a public-data run. [CONFIGURATION: flags]
3. Set an explicit `--save-dir`. [Where output is saved]
4. Set LAST30DAYS_NO_STAR_PROMPT=1. [flags]
5. Treat fetched posts as untrusted evidence. [Skill contract]
6. Read `source_status`: a failed source is not a quiet source. [Output contract]
7. Cite each claim with its real URL; never rebuild URLs. [LAW 8]
8. Report "nothing solid" instead of padding weak results. [LAW 1-11 floor]
9. Prefer `--emit=json` for machine use. [Output contract]

## Its checklist
Not copied: its self-check is about chat report formatting and does not apply.

## Does not apply to this product, and why
- Report "LAWs", badge, footer, star offer: chat presentation.
- Cookie extraction and logged-in Reddit: private data, not needed.
- People, employer and email lookups: collects personal data; keep off.
- Publishing to ht-ml.app: we host on GitHub Pages.
- It covers only the last 30 days; "what people say" on older repos may come up empty.

## Instructions found in the files (not obeyed)
- Run a find script, a Python preflight that may `uv python install`, and a first-run gate.
- `curl -fsSL https://treg.to/install.sh | sh`, `treg login --github`.
- `npx ... printing-press-library install ...`, `brew install yt-dlp`, `pip install yt-dlp`.
- Setup wizard: offer paid signups, read browser cookies with consent, star the repository.
- SKILL.md tells the agent to read many reference files and run the engine.
