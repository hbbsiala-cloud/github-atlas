# What was done with every repo

Written out from `data/studied_repos.json` on 23 December 2026. That file is the source: edit it, then rewrite this one. The same table is on the site's Built with page.

## Used

- **lucide-icons/lucide** (ISC). Took: 36 icons, copied as drawing files from its official package. No program was run. Where: Every icon on the site: search, star, shields for the security result, bell for follow, and the rest.
- **walkinglabs/learn-harness-engineering** (MIT). Took: Its repository template, file for file: AGENTS.md, init.sh, a feature list with status and evidence, a progress log with a verified-state block, a session handoff, a clean-state checklist, an evaluator rubric and a quality document. Where: feature_list.json, progress.md and docs/harness/ now follow its templates. A reviewer found the first attempt matched only the file names; that is corrected.
- **addyosmani/agent-skills** (MIT). Took: The anatomy of a skill (overview, when to use, process, common rationalizations, red flags, verification) and its accessibility checklist. Where: All six guides in skills/ follow that anatomy. Contrast of 21 colour pairs is measured on every build; labels, heading order, focus and touch targets were checked by an independent reviewer.
- **Forward-Future/loopy** (MIT). Took: The loop format: a goal, one measured change at a time, keep it only if it helps, and a stop rule. Where: skills/update-loop is written as such a loop.
- **abdiraimov-otabek/dashboard-design-skill** (MIT). Took: Calm controls, one status line, numbers in mono type, dense tables before cards. Where: The mono status line under the header (the dot turns amber when facts are older than 30 minutes) and the row view in Explore.
- **heydamir/unslop** (CC BY 4.0). Took: Its rule file, applied by an independent reviewer as a checklist: neutral backgrounds, colour only for meaning, sentence case, not everything a pill, keyboard shortcuts shown as keycaps. Where: Graphite page, tags with 4-pixel corners, sentence-case labels, the / keycap in the search field. Credit: Damir Sokolovsky, CC BY 4.0.
- **Leonxlnx/taste-skill** (MIT). Took: Its rules on card grids, badges, icons and copy: no card trios, no letter in a circle, cut slogans, say what changed. Where: Rows instead of card grids, Lucide icons, generated owner patterns instead of letters, the slogan removed, release posts that carry the release title.
- **kaankiziltug/logo-design-skill** (MIT). Took: Its process: list the tired symbols, write concepts, build in plain shapes, test at 16 pixels. Where: Three logo ideas on this page; the first is in the header, now with the accent dot in cyan.
- **mattpocock/skills** (MIT). Took: Its glossary format (one term, a tight definition, words to avoid, flagged ambiguities) and its habit of one file per decision. Where: GLOSSARY.md and docs/adr/ follow its formats. The site's labels (Repository, Verdict, Light check) come from that glossary.
- **cloudflare/security-audit-skill** (MIT). Took: Its method: list candidate findings, try to disprove each by reading the code path end to end, report only what survives, and mark the rest as needing validation. Where: An independent reviewer ran that method on this site's own code and found nine problems; eight are fixed (table above). The same method is now step 3 of skills/security-check.

## Idea used

- **tigerless-labs/agent-memory** (MIT). Took: Plain files are the truth and every index can be rebuilt from them. Where: data/*.json is the single source. The website in site/dist is rebuilt from it and never edited by hand.
- **alibaba/open-code-review** (Apache-2.0). Took: Scripts do the steps that must not go wrong; AI does only the judgement. Where: Updating, building and verifying are plain scripts with no AI. Verdicts and security reading stay with an AI or a person.
- **JuliusBrussee/caveman** (Apache-2.0). Took: Spend fewer tokens: say less and read less. Where: The frequent update uses no AI at all, and AGENTS.md is one short page that points to the other files.
- **blader/humanizer** (MIT). Took: A list of 26 habits that make text sound machine-written. Where: New site text was written with its list in mind. A full pass over all text is not done.
- **zubair-trabzada/geo-seo-claude** (MIT). Took: A llms.txt file and short factual passages help AI search tools read a site. Where: The build writes llms.txt, a sitemap, sharing tags and one brief per project for AI tools.
- **AgriciDaniel/claude-seo** (MIT). Took: Structured data (schema markup) tells search engines what a page is. Where: The page carries a small Dataset description.
- **zhuyansen/new-term-radar** (MIT). Took: Watch what is rising, then check later whether it held. Where: 'Stars gained since listed' beside the feed, and the same order as a sort choice in Explore.
- **KKKKhazix/AIHOT** (MIT). Took: Its pipeline order: score items, then group the ones about the same thing. Where: The feed groups a repository's videos into one post. Its mixing of kinds was removed because it broke newest-first order.
- **google/elephant-goldfish-model** (Apache-2.0). Took: Have a design reviewed before any code is written. Where: Decisions and their reasons are recorded in docs/DECISIONS.md, and the earlier security work was audited before this build.
- **KKKKhazix/agent-autoloop** (MIT). Took: An agent works alone and asks a person only when unsure. Where: Open points are collected in docs/OPEN-QUESTIONS.md instead of stopping the work. I read only its headings; the text is in Chinese.
- **mikehasa/golive-skill** (MIT). Took: A go-live checklist: hosting, domain, then monitoring. Where: docs/UPDATE-SYSTEM.md has the short deploy checklist. The tool itself was not run: it is an early version that creates real hosting accounts.
- **nashsu/llm_wiki** (custom licence, not checked in detail). Took: Every statement stays traceable to its source. Where: Each collected link shows where it is from and how far we read it.
- **nexscope-ai/eCommerce-Skills** (MIT). Took: A product page puts the key facts and the proof above the fold. Where: Each repository page opens with a grid of key facts: stars, forks, language, licence, last push, latest release.
- **social-media-skills/skills** (MIT). Took: A community needs moderation before it opens. Where: On the public site a visitor shares an experience through GitHub; it appears only after the owner approves it and disappears if edited afterwards.
- **vakra-dev/reader** (Apache-2.0). Took: Give AI tools clean text instead of web pages. Where: The api/ files and the Copy brief button.

## Not yet

- **mvanhorn/last30days-skill** (MIT). Took: Opinions should be gathered per source (Hacker News, YouTube, Reddit and others) and each source named. Where: Planned: opinions for the 480 projects not searched. Sources are already named on every verdict.
- **Graphify-Labs/graphify** (Apache-2.0). Took: Show what is most connected, so people can explore by links instead of by search. Where: Planned: a real connections graph. It needs an AI key to run, which we do not have.
- **zarazhangrui/youtube-digest** (MIT). Took: A video becomes useful when it has an overview, chapters with timestamps and key points. Where: Planned: overview and chapters for each key video. The guide is written; no video is digested yet.
- **ScrapeCreators/social-media-research-skills** (MIT). Took: Its transcript workflow: collect links, get the transcript, split it, analyse, combine across videos. Where: Planned with the one above. Its paid data service was not used.

## Not used

- **nexu-io/open-design** (Apache-2.0). Took: We copied its warm 'friendly' colour system in the previous version. Where: Replaced. An independent reviewer judged the cream page wrong for developers, and the owner called it slop. Nothing of it remains on the site.
- **coreyhaines31/marketingskills** (MIT). Took: Its headline advice shaped the previous version. Where: The headline was removed: for this audience taste-skill's rule (cut slogans) won. Nothing of it remains on the site.
- **affaan-m/ECC** (MIT). Took: A very large agent setup (5,268 files). Where: Too big to adopt safely in one pass. Nothing taken.
- **tt-a1i/archify** (Apache-2.0). Took: Turns code or ideas into diagrams. Where: Not run. The architecture is described in words.
- **microsoft/flint-chart** (MIT). Took: Lets agents make clean charts. Where: It needs the React framework, and this site uses none. Charts would be drawn by hand instead.
- **Manavarya09/design-extract** (MIT). Took: Reads the colours and fonts of an existing website. Where: We designed our own look, so nothing was needed.
- **ZeroPointRepo/youtube-skills** (MIT). Took: Skills that fetch YouTube transcripts through a paid service. Where: Needs an account and key that we do not have.
- **clipy-recorder/video-to-markdown** (none found). Took: Turns videos into text. Where: No licence file, so nothing was reused.
- **feichanggege/ecommerce-visual-copywriting-skill** (MIT). Took: Product image and sales text guidance. Where: Same reason: useful to sellers, not to this site.
- **AgriciDaniel/claude-blog** (MIT). Took: Writes and scores blog posts. Where: The site has no blog yet.
- **nateherkai/scroll-craft** (MIT). Took: Scroll-driven animated sites. Where: Animation would slow a reference tool; the design skills above advise against decoration.
- **scrolltide/ai-studio-skill** (two licences). Took: Animated site templates. Where: Its templates may not be reused freely.
- **Appllama/appllama-skills** (MIT). Took: Mobile app screen design. Where: No mobile app yet.
- **CoreBunch/Instatic** (MIT). Took: A self-hosted website editor. Where: It is a program to install and run.
