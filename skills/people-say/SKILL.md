---
name: people-say
description: Finds what people who tried a project say, and records a verdict with sources. Use for projects marked not searched.
---

## Steps
1. Search by source: Hacker News, YouTube, Reddit, X, blogs, the project's own issue list. Open each page you cite.
2. Separate people who used it from people who only talk about it. Note maker's own claims as such.
3. Choose one label from `GLOSSARY.md`. TOP needs several independent users reporting it works.
4. Write at most 3 plain sentences: the best evidence, the main catch, and what you could not find.
5. Save in `data/verdicts.json` with `level`, `label`, `text`, and every source as name and https link.

## Verify
`sh init.sh` passes. Another reader can open each source and find what you said.
