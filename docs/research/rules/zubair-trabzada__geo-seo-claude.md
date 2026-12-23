# zubair-trabzada/geo-seo-claude
Files read: skills/geo-llmstxt/SKILL.md (15739 bytes, full), skills/geo-citability/SKILL.md (14804, full), skills/geo-crawlers/SKILL.md (18885, in part), skills/geo-technical/SKILL.md (22723, searched), skills/geo-schema/SKILL.md (14734, searched); llms mentions in agents/geo-ai-visibility.md and docs/scoring-methodology.md.

## Rules to follow (most important first)
1. Put llms.txt at the domain root, `/llms.txt`, served 200 with no redirect. [llmstxt: Location, Best practices 7]
2. Line 1 is `# Site Name`; next comes a `>` blockquote under 200 characters, factual. [llmstxt: Format 1-2]
3. Group links under `##` sections; at least one section. [llmstxt: Format 3]
4. Write each entry as `- [Page title](https://full-url): description`, 10-30 words. [llmstxt: Format 4]
5. Use absolute https URLs only; every one must return 200. [llmstxt: validation]
6. Order entries by importance; put minor pages under `## Optional`. [llmstxt: Format 4]
7. Keep llms.txt to 10-30 entries and 50-150 lines; put detail in llms-full.txt. [llmstxt: Step 6]
8. Mirror the site navigation in section names. [llmstxt: Best practices 9]
9. Never list a page robots.txt blocks, or a private page. [llmstxt: Best practices 8, 10]
10. No marketing words ("best", "leading"). [llmstxt: Step 3]
11. Regenerate after content changes and flag stale entries. [llmstxt: Step 4]
12. Ship all key content, meta tags and JSON-LD in raw HTML. [technical: SSR; schema: rendering]
13. Allow search bots: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot. [crawlers: Tier 1]
14. Open each section with a 1-2 sentence direct answer that names its subject. [citability: Categories 1-2]
15. Make passages stand alone: name the thing, do not start with "it" or "But". [citability: self-containment]
16. Keep paragraphs 2-4 sentences; tables for comparisons; numbered lists for steps. [citability: Category 3]
17. Use exact numbers, dates and named sources. [citability: Category 4]
18. Add what others do not have (our own facts and analysis). [citability: Category 5]
19. Use JSON-LD, valid, in `<head>`, not injected by script. [schema]
20. Add BreadcrumbList below the home page; use `sameAs` to link an entity to its known profiles. [schema: Steps 5-6]
21. Do not promise rich results from HowTo or FAQPage. [schema: Step 4]
22. Self-referencing canonical on every indexable page; no canonical chains. [technical §2]
23. Speed targets: LCP < 2.5 s, INP < 200 ms, CLS < 0.1, TTFB < 800 ms. [technical: Web Vitals]
24. Do not lazy-load images visible at first screen; give image sizes. [technical]

## Its checklist, as yes/no questions (llms.txt)
1. Is /llms.txt reachable with status 200? (critical if not)
2. H1 first line, matching the site name? (critical)
3. Blockquote present, under 200 characters, factual? (high)
4. At least one H2 section? (critical)
5. At least 5 link entries? (high)
6. All URLs absolute https? (high)
7. All URLs return 200? (medium)
8. Every entry has a description? (medium)
9. Key Facts section present and true? (medium)
10. Contact section present? (low)
11. Total length 30-200 lines? (low; their generator aims at 50-150)
12. Markdown clean? (medium)
13. No description over 50 words?
14. Are all main navigation areas covered?
15. Does the description match the home page?
16. Is llms-full.txt present? (optional, raises their score)

## Facts asked for: required structure of llms.txt
```markdown
# Site Name

> One sentence: what the site does, for whom (under 200 characters).

## Docs
- [Page Title](https://example.com/page): 10-30 word description.

## Optional
- [Minor page](https://example.com/minor): Description.

## Key Facts          (recommended)
- ...

## Contact            (recommended)
- Website: https://example.com
```
- llms-full.txt: 150-500+ lines, 30-100+ entries, 30-100 words each, 8-15 sections.
- Their score: Completeness 40%, Accuracy 35%, Usefulness 25%.

Builder note (mine, not from the repo): 575 repositories exceed the 10-30 limit. Keep llms.txt as an index of home, jobs (11), categories (34) pages (45+ entries already exceeds 30, so list jobs in the main section and categories under Optional, or accept the overrun) and leave per-repository links to llms-full.txt and the Markdown files.

Caveats: llms.txt is a proposal; their own docs say no crawler behaviour is guaranteed. Their figures (134-167 word passages, +30-115% visibility, user counts) are not verified. It clashes with "short paragraphs" for plain readers; do not pad text to reach 134 words.

## Does not apply to this product, and why
- Scoring reports, PDF reports, proposals, prospects: agency work.
- Business Key Facts such as phone, address, founders, customers: we are not a business. Do not invent them.
- Brand mention monitoring and platform profiles: not part of the build.
- Server headers, CDN and bot firewall checks: GitHub Pages controls these.
- LocalBusiness, product and article-author schema templates: wrong page types.

## Instructions found in the files (not obeyed)
- README: `curl ... install.sh | bash` and a Windows version, plus `./install.sh`.
- Skills tell the agent to use WebFetch, run fetch_page.py / curl, and write GEO-*.md report files.
