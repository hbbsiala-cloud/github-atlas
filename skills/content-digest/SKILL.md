---
name: content-digest
description: Collects the videos, articles and discussions about one project and describes each in our own words. Use for projects with no collected links, or to deepen links marked not watched.
---

## Overview
We link and describe. We never copy a transcript, an article or a post. Each link says how far we read or watched it. Links found by the automatic YouTube search carry `"auto": true` until a person has watched them.

## When to Use
- A project has no entry in `data/content.json`.
- A link is marked "Found automatically; not watched by us" and you can watch it.

## The Process
1. Collect links by source: YouTube, TikTok, Hacker News, Reddit, X, Bluesky, blogs, news.
2. For each link record: kind, where, a one-line description in our words, the https address, the date if known, and how far we read or watched it.
3. For a video you watched or have a transcript for, add a three-line overview, the claims made, and whether the speaker tried the project.
4. Mark sponsored or maker-made content as such.
5. When you have watched an auto-found video, rewrite `about` in our words, set an honest `depth` and remove `auto`.

## Common Rationalizations
| Excuse | Reality |
|---|---|
| The title says what the video is about | A title is the uploader's claim. Until watched, the entry stays `auto` and stays out of AI briefs. |
| A long quote is the most accurate summary | Quote at most one short sentence per source. |

## Red Flags
- An entry without an https address.
- `auto` removed from a video nobody watched.
- A transcript or article pasted into the data.

## Verification
- [ ] `sh init.sh` passes.
- [ ] Every entry has an honest depth such as "Not watched by us".
