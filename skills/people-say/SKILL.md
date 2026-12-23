---
name: people-say
description: Finds what people who tried a project say, and records a verdict with sources. Use for projects marked not searched.
---

## Overview
A verdict is one label from `GLOSSARY.md` plus at most three sentences, backed by links a reader can open.

## When to Use
- A project has no entry in `data/verdicts.json`.
- A verdict is older than three months and the project is popular.

## The Process
1. Search by source: Hacker News, YouTube, Reddit, X, blogs, the project's own issue list. Open each page you cite.
2. Separate people who used it from people who only talk about it. Mark the maker's own claims as such.
3. Choose one label. Top needs several independent users reporting it works.
4. Write at most 3 plain sentences: the best evidence, the main catch, and what you could not find.
5. Save in `data/verdicts.json` with `level`, `label`, `text`, and every source as name and https link.

## Common Rationalizations
| Excuse | Reality |
|---|---|
| It has 50,000 stars, so it is Top | Stars show interest, not that it works. |
| One enthusiastic video is enough | One source is Promising at most. |

## Red Flags
- A source you did not open.
- A label without any user report.
- Text copied from a source instead of described.

## Verification
- [ ] `sh init.sh` passes.
- [ ] Another reader can open each source and find what you said.
