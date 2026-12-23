# Progress log (newest first)

## 2026-12-23, session 6: colour back, repos used with visible effect
- Owner: the redesigns removed what he liked; use the repos, show their impact, keep colour.
- Colours and corners now come from open-design's "colorful" system (tokens copied, Apache-2.0). Category colour is back on cards.
- Feed groups a project's items and mixes kinds (AIHOT idea). "Growing fastest since listed" added (new-term-radar idea).
- Project pages open with a line of key facts (eCommerce-Skills idea).
- Public sharing: visitors open a GitHub issue; it shows on the site after the owner adds the label `approved`. Parser tested offline only.
- New tab "Built with": status of all 42 studied repos, pictures of each stage, three logo ideas, measured contrast.
- Sharing tags, canonical link and sitemap added.
- Rule kept: no program from an unchecked repo is run.

## 2026-12-23, session 5: social design
- Owner asked for a 2027 social-media feel, quality over quantity.
- Replaced the dark header with a sticky app bar: logo, one search box that works from every tab, quiet tabs. On phones the tabs sit at the bottom.
- Feed is now a timeline of posts: avatar, project, kind, source, time, Follow button. Releases from GitHub are posts with real dates. On the public site, makers' GitHub pictures and YouTube thumbnails load; on Claude a coloured letter stands in.
- Highlights rail: just released, most starred, projects you follow.
- Project page shows last code change, latest release and licence from the live facts.
- Not done: the YouTube collector has not had its first daily run; no video digested; no field test run.

## 2026-12-23, session 4: public deployment
- Repository hbbsiala-cloud/github-atlas created by the owner; project pushed.
- First update run with GitHub's token worked: stars, licence, last push and latest release for 546 of 548 projects.
- Added `pipeline/collect_youtube.py` and a daily workflow (needs the YOUTUBE_API_KEY secret, which the owner added). Not yet run.
- Pages source set to GitHub Actions by the owner.

## 2026-12-23, session 3: feed, content, AI-ready data, design pass
- Owner's feedback: design and content repos were studied but not used; no social feed visible.
- Read the rule files of unslop, taste-skill, dashboard-design-skill, logo-design-skill, marketingskills and applied them to the page (see `docs/REPO-USAGE.md`).
- Added: feed, content wall (304 links, 69 projects), follow, AI briefs, `api/` files, `mcp/atlas_mcp.py`, test sheets, two new skills.
- Update schedule set to every 5 minutes for the public site.
- Not done: no video digested, no field test run, content for 479 projects missing, public site not online.

## 2026-12-23, session 2: first full build
- Studied 24 repos read-only; see `docs/REPO-USAGE.md`.
- Catalogue grew from 273 to 548 projects (all spreadsheet lists; one adult project left out as marked).
- New site in `site/template.html`; build, update and verify scripts in `pipeline/`.
- Full update run in git mode: 548 projects in about 2.5 minutes. 546 reachable.
- Found and fixed: updater crashed on a bad token (now falls back to git); one network hiccup marked a live project as gone (now needs two failed runs); month-only dates broke sorting (now normalised and verified).
- Not done: see `feature_list.json`.

## 2026-12-23, session 1: security check and audit
- Light check of 27 TOP and PROMISING projects: 24 passed, 3 on hold.
- Audit: scanner caught 15 of 30 planted cases; 7 projects changed after the check.
