# 1. Graphite look for the GitHub visitor

Date: 2026-12-23. Status: accepted.

## Context
The owner called the yellow version slop and asked for the design to start from who the site is for. An independent reviewer defined that visitor (docs/PERSONA.md) and listed twelve faults against unslop and taste-skill.

## Decision
Neutral graphite chrome, dark unless the visitor picks light, one cyan accent that is not GitHub's blue or green. Colour lives in the content: category dots, map blocks, owner pictures, video thumbnails. IBM Plex, served from the site. Lucide icons.

## Consequences
The owner likes colour; the chrome is now quiet. If he wants more, raise it in content first (map, category dots), not in the page background. Every pair is measured by `pipeline/contrast.py`.
