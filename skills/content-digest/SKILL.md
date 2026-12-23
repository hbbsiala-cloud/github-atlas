---
name: content-digest
description: Collects the videos, articles and discussions about one project and describes each in our own words. Use for projects with no collected links, or to deepen links marked not watched.
---

## Rules
We link and describe. We never copy a transcript, an article or a post. Quote at most one short sentence per source.

## Steps
1. Collect links by source: YouTube, TikTok, Hacker News, Reddit, X, Bluesky, blogs, news.
2. For each link record: kind, where, a one-line description in our words, the address, and how far we read or watched it.
3. For a video you can watch or get a transcript for, add: a three-line overview, chapters with timestamps, the claims the speaker makes, and whether they tried the project themselves.
4. Mark sponsored or maker-made content as such.
5. Save in `data/content.json` under the project.

## Verify
`sh init.sh` passes. Every entry has an https address and an honest depth such as "Not watched by us".
