# Auriti-Labs/geo-optimizer-skill
Files read: README.md (37114 bytes, main sections; the end may not all have been displayed), SKILL.md (21192), AGENTS.md (9876), plugins/geo-optimizer/skills/geo-optimizer/SKILL.md (21192, identical to SKILL.md). NOT RUN. Source code not in the local copy; facts are as documented.

## Facts asked for

### Audit command
- `geo audit --url https://site --format json --no-plugins`
- Many pages: `geo audit --sitemap https://site/sitemap.xml --max-urls 25`
- Gate: `--threshold 70` exits 1 below 70.
- Without install: `uvx --from geo-optimizer-skill geo audit --url https://site`

### Needs
- Python 3.10+. PyPI package `geo-optimizer-skill`; `pipx install geo-optimizer-skill` or `pip install`.
- Versions: SKILL.md expects 4.32.1 or later; README says current is v4.34.1.
- Libraries: click, requests, beautifulsoup4, lxml, urllib3, rich. Extras: [pdf], [llm], [mcp].
- No API key for audit.

### Local folder or live URL?
- `audit` takes a live public URL or sitemap only. Private, loopback and internal addresses are blocked, so a local preview server cannot be audited.
- Local files work only for `geo schema --file index.html --analyze` (and `--inject`, which edits the file after writing a .bak) and `geo logs --file`.
- So: audit after deploying to GitHub Pages.

### Hosts contacted
- audit/access/diff/perception/fix: the target URL, its redirects, and sitemap pages when asked.
- `logs --fetch-ip-ranges`: 7 vendor range files (hosts not named). `citations`: the LLM/SERP API you configure (paid, needs key).
- No telemetry and no update check are claimed. `uvx`/pip will contact the package index.

### Writes
- Nothing for a plain audit. Possible: geo-report.pdf, ~/.geo-cache, ~/.geo-optimizer/tracking.db (old records are deleted after 90 days), ./geo-fixes/ with `fix --apply`.
- It reads `.geo-optimizer.yml` from the working folder, which can change URL and output.

### Output
- Score 0-100. Bands: 0-35 critical, 36-67 foundation, 68-85 good, 86-100 excellent.
- Formats: text, json, rich, html, pdf, github, sarif, junit.
- Categories (points): google_ai 20, robots 14, schema 14, content 14, brand_entity 12, meta 11, llms 6, signals 6, ai_discovery 3. Rubric v5 is default; compare only same `score_version`.
- Plus a separate citability score (47 checks) and informational checks.

## Rules to follow (usable for our build without running the tool)
1. Return 200, no noindex, Googlebot not blocked. [G-INDEX]
2. No nosnippet or very small max-snippet. [G-SNIPPET]
3. Exactly one absolute canonical in `<head>`, equal to the final URL. [G-CANONICAL]
4. Show a date that matches datePublished/dateModified; none in the future. [G-DATES]
5. Show an author. [G-BYLINE]
6. Use real `<a href>` links, no `#/` routes. [G-LINKS]
7. Include the viewport meta. [G-VIEWPORT]
8. Declare the sitemap in robots.txt. [G-SITEMAP]
9. Make JSON-LD name/headline appear in visible text. [G-SD-VISIBLE]
10. Allow OAI-SearchBot, PerplexityBot, Claude-SearchBot, Applebot, Googlebot. [Step 2]
11. llms.txt: H1, blockquote, H2 sections with described links, under 200 lines. [Step 3]
12. Provide title, description and Open Graph tags. [Scoring: meta]
13. Set `<html lang>`, offer an RSS/Atom feed. [Scoring: signals]
14. Cite sources, add real numbers and quotes; do not stuff keywords. [Step 5]
15. Optional small points: ai.txt, summary.json. [ai_discovery]
16. Preview `fix` first; apply only with consent. [Rules for agents 2]
17. Use `--no-plugins` and check the config file first. [Rules for agents 3-4]

## Its checklist
The G-checks above (rules 1-9) are its yes/no items; other category checks are only summarised in the files read.

## Does not apply to this product, and why
- `citations`, monitor, track, GeoReady hosted plans: paid or ongoing services.
- MCP server, web demo, plugins: not needed for one check.
- Markdown negotiation and X-Robots-Tag headers: GitHub Pages cannot set them.
- Knowledge Graph / Wikipedia presence points: a new site cannot create these.
- `fix --apply` output: our Python build generates these files itself.
- Note: on a project page (user.github.io/repo), root robots.txt and llms.txt are not under our control; use a custom domain or user site.  (Builder note, mine.)

## Instructions found in the files (not obeyed)
- AGENTS.md "Graft" block: tells agents to run `graft map`, `graft ask`, `graft build` before reading files.
- SKILL.md: run `geo --version` before anything; ask the user to install.
- README: star the repo, install commands, plugin install, signup links.
