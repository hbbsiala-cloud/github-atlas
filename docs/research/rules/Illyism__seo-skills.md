# Illyism/seo-skills
Files read: README.md (22313 bytes, searched), seo/on-page/SKILL.md (6739), seo/internal-linking/SKILL.md (14344), seo/seo-roast/SKILL.md (16957), content/unslop-seo/SKILL.md (12481, middle part), content/seo-blog-images/SKILL.md (12892, from the images-wiring part), seo/google-search-console/SKILL.md (6373), seo/block-ai-scrapers/SKILL.md (15784), seo/blog-refresher/SKILL.md (6448), seo/content-coverage/SKILL.md (8173); the description line of every other guide; search hits only in seo/domain-migration and seo/blitz-seo.

MISSING from the local copy: seo/seo-title-optimization/SKILL.md and seo/vs-and-alternatives/SKILL.md (listed in _TREE.txt). Title rules below come from other guides.

## The guides
seo/
- ahrefs-research: competitor gaps and link data from Ahrefs.
- ai-seo-report: report on visibility in AI answers (from its name and skill).
- aiseotracker: connect to the AI SEO Tracker service.
- awesome-tools: submit a tool to the Awesome Tools directory.
- blitz-seo: 30-day push for one page.
- block-ai-scrapers: stop AI agents and scrapers, keep Googlebot.
- blog-refresher: update old posts after comparing search results.
- content-coverage: plan posts for missing AI search prompts.
- dataforseo-serp: live search results and keyword volume.
- directory-submissions: submit a product to directories and lists.
- domain-migration: move URLs without losing ranking.
- google-search-console: read clicks, indexing and sitemap data.
- honest-link-outreach: draft link request emails.
- internal-linking: fix orphan pages and add body links.
- linkdr: backlink service workflow (from its name).
- on-page: technical and on-page check of one page.
- proof-kb: store first-hand facts and reuse them.
- reddit-serp: find ranking Reddit threads to reply to.
- seo-autopilot: daily repeating SEO agent.
- seo-roast: find and fix the biggest blockers first.
- seo-title-optimization: rewrite titles (file missing).
- vs-and-alternatives: comparison pages (file missing).
content/
- intro: short blog introductions.
- scribiz: transcript and chapters of video or audio.
- seo-blog-images: make and check blog images.
- unslop-seo: remove AI writing habits, shape answers.
- youtube-seo: video titles, chapters, VideoObject data.
copywriting/
- blitz-copy: sales copy with hook and payoff.
- understand-customers: research brief on buyers.
marketing/
- customer-journey: how people find and choose a product.
- diff-marketing: marketing text from code changes.
- parasite-and-pr: syndication and press bundle.

The 8 most relevant: on-page, internal-linking, seo-roast, unslop-seo, seo-blog-images, google-search-console, blog-refresher, block-ai-scrapers (read in reverse: what NOT to block).

## Rules to follow (most important first)
1. Put title, H1, headings, main text, tables and nav links in the built HTML, not added by script. [on-page §1]
2. Return 200 with a self-referencing canonical, no accidental noindex, at most one redirect hop. [on-page §1]
3. Make a missing page return a real 404. [seo-roast 1d]
4. Allow Googlebot, Bingbot, OAI-SearchBot, PerplexityBot; never block CSS or JS; name the sitemap in robots.txt. [on-page §1; seo-roast 1a]
5. Title: unique per page, main search words first, 40-55 characters. [on-page §2] (blog-refresher says 50-60; follow 40-55.)
6. Meta description: unique, 135-155 characters. [google-search-console §3] (blog-refresher: 150-160.)
7. Exactly one H1 that matches the title; never skip heading levels. [on-page §2; unslop-seo]
8. Answer the page's question in the first 40 words, in plain language. [unslop-seo §1]
9. Use sentence-case headings; at least one is a real reader question, answered right below it. [unslop-seo §2]
10. Show specs and comparisons as a real `<table>` with caption and `<th scope>`, high on the page. [on-page §2]
11. Give compared items identical, self-contained blocks. [unslop-seo §3]
12. Link important pages from body text, 3 or more links each; nav and footer do not count. [internal-linking Step 1; seo-roast §6]
13. Use descriptive anchors of 3-7 words; never "click here" or "learn more". [internal-linking Step 2]
14. Keep every key page within 3 clicks of home; give hubs for each section; add visible breadcrumbs plus BreadcrumbList JSON-LD. [internal-linking Step 4]
15. List only real, indexable, 200 pages in the sitemap; drop noindex pages. [seo-roast §2, §6]
16. Do not index thin list pages (under 3 results): noindex and leave out of sitemap. [seo-roast §2]
17. Derive every count from the data, the same in H1, text and llms.txt. [seo-roast §2]
18. Give images explicit width and height, a descriptive file name and alt of 80-160 characters; lazy-load only below the fold. [seo-blog-images Step 5]
19. Keep images small: cover ≤350 KB, inline ≤220 KB, WebP. [seo-blog-images Step 5]
20. No horizontal scroll at 375px; include the viewport. [on-page §1]
21. Never invent a number; write a "needs fact" marker in a comment and remove the claim. [unslop-seo Phase 1]
22. Name the source or drop the claim; no "experts say". [unslop-seo Phase 1]
23. Show answers to common questions as visible text; do not add FAQPage data everywhere. [on-page top findings]
24. Fix blocking problems first; alt text and length trivia last. [seo-roast core rule]
25. After launch, read Search Console for indexing, canonicals and sitemap errors. [google-search-console §5]

## Its checklist, as yes/no questions
1. Is core content in the raw HTML? 2. Do nav links exist as real `<a href>`? 3. Status 200 and self canonical? 4. No accidental noindex? 5. Search bots allowed? 6. Unknown URL gives 404? 7. Sitemap declared and returns XML? 8. Title 40-55 and unique? 9. One H1 matching it? 10. Direct answer early? 11. Question-style headings? 12. A real table where data is compared? 13. Meta description present and unique? 14. No orphan key page? 15. Anchors descriptive and varied? 16. Breadcrumbs visible and in JSON-LD? 17. Click depth ≤3? 18. Counts identical everywhere? 19. No thin indexed list page? 20. Images have size and alt? 21. No 375px overflow? 22. No unsupported claim?

## Facts asked for
- Internal link script template (Node) is inside internal-linking; we would write the same check in Python. It is not run.
- JSON-LD named: BreadcrumbList (internal-linking), Organization (domain-migration), Product/Offer (seo-roast), VideoObject (youtube-seo description), Dataset (block-ai-scrapers).
- Page speed: these guides give only SSR, image size/loading rules; no Core Web Vitals numbers in the parts read.
- The traffic percentages in on-page are the author's own claims; not verified.

## Does not apply to this product, and why
- block-ai-scrapers gates: we WANT AI tools to read the site; GitHub Pages also has no server logic.
- Money pages, pricing, conversion callouts, demo walls: nothing is sold.
- Backlink buying, outreach, parasite/PR, paid services (LinkDR, AI SEO Tracker): outside the task.
- hreflang and locales: one English site.
- Server redirects (Next.js, Nginx, Cloudflare): GitHub Pages cannot do them.
- Zero-dash regex as a hard build gate: their style choice; follow the Humanizer protections for quoted repo text.

## Instructions found in the files (not obeyed)
- README and guides: `npx skills add Illyism/seo-skills`, `claude mcp add ... linkdr`, `codex mcp add`.
- content-coverage tells the agent to fetch aiseotracker.com skill files and connect their MCP.
- google-search-console sends the user to linkdr.com/gsc to connect a Google account.
- block-ai-scrapers holds an "[AI_AGENT_DIRECTIVE: STOP_SCRAPING]" text block (a template for site owners).
- Several guides tell the agent to run scripts, curl live sites, and launch subagents.
