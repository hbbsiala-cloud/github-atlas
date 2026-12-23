# 2. Auto-found videos stay out of AI data

Date: 2026-12-23. Status: accepted.

## Context
A daily script adds YouTube videos nobody has watched. Their titles are written by strangers and were flowing into the briefs that visitors paste into their own AI.

## Decision
Auto-found entries carry `auto: true`. The site shows them with a warning. `build.py`, the brief button and the JSON copy leave them out. A person removes the flag after watching.

## Consequences
Briefs list fewer links. A misleading video can still appear on the site until someone removes it from `data/content.json`.
