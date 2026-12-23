# cathrynlavery/diagram-design
Files read: skills/diagram-design/SKILL.md (24763 bytes)

MISSING locally: there is no references/ folder next to SKILL.md. Upstream: skills/diagram-design/references/ (drawing-checklist.md, primitives-core.md, layout-budget.md, style-guide.md, visual-type-guide.md), plus scripts/ and assets/.
The §9 "taste gate" checklist is in drawing-checklist.md and could NOT be read.

## Rules to follow
1. Give each SVG role="img" and aria-labelledby for title and desc. [§12 Accessible SVG]
2. Put <title> first inside <svg>, 60 characters or fewer. [§12]
3. Write <desc> as one sentence about content, not geometry. [§12]
4. Use unique ids "<slug>-title" / "<slug>-desc". [§12]
5. Mark decorative SVG aria-hidden="true". [§12]
6. Delete until nothing can be removed; aim density 4/10. [§1]
7. At most 9 nodes; beyond, split into overview plus detail. [§7]
8. At most 12 arrows, 2 accent elements, 2 callouts. [§7]
9. Make every node a distinct idea; remove self-evident lines. [§1]
10. Accent only 1 or 2 focal elements. [§5 Focal rule]
11. Keep arrow labels to 14 characters. [§6.2]
12. Put labels on opaque masks, 6 to 10px off the line. [§6.2]
13. Do not stack strokes; offset parallel routes 12px or more. [§6.3]
14. Never run a connector behind an unrelated box. [§6.5]
15. Use right-angle elbows (r=8), not diagonals. [§6.1]
16. Size nodes, gaps and padding on a 4px grid. [§7]
17. Make meaning complete without JavaScript or motion. [§12 Output]
18. Under reduced motion show the full static frame, no playback. [§12]
19. Limit motion to 8 steps, 12 items, 2 at once. [§7]
20. Interactive view: check hover, keyboard focus, pin, follow, clear, filter. [§10 Interactive]
21. With JavaScript off or printing, keep the whole graph readable. [§10]
22. Draw only relationships the source supports; invent nothing. [§10; §11]
23. Treat imported labels and links as untrusted data. [§11]
24. Prefer a table or list when it says the same. [§2, §3]
25. Fit node size to the longest label; test narrow screens. [§10]

## Its checklist, as yes/no questions
(Assembled from SKILL.md §7, §10, §12. NOT the original §9 gate, which is missing.)
1. Would the reader learn more from this than from a paragraph or table?
2. Nine nodes or fewer (or split)?
3. Twelve arrows, two accents, two callouts at most?
4. Does the svg have role="img" and aria-labelledby?
5. Is <title> first and short, and <desc> one content sentence?
6. No clipped or overlapping text?
7. Is every label next to its own connector?
8. Does no connector cross an unrelated box or end in empty space?
9. Are connectors neither stacked nor converging?
10. Are gaps between peers even, with no dense cluster beside an empty band?
11. Is nothing cut at the viewBox edge?
12. Is text readable at 100%?
13. Complete with JavaScript off and with reduced motion?
14. Has it been rendered and looked at (or is "not visually reviewed" stated)?

## Exact values
None asked. Stated defaults: paper #f5f5f5, ink #2d3142, accent #bf4520 (shipped skin, not for this product). Fonts in the default skin: Instrument Serif, Geist, Geist Mono.

## Does not apply to this product, and why
1. The 9-node budget for the map itself: 11 jobs, 34 categories and many stars are an explorer, not a diagram. Apply it per level where possible; where a level exceeds 9 (11 jobs; large categories) rely on grouping and the readable list. This is a real conflict, not a pass.
2. Orthogonal connectors: a radial sky map uses radial placement and few or no connectors.
3. Style-guide onboarding gate and brand profiles: the product has its own tokens.
4. draw.io/Mermaid/Excalidraw/PlantUML import and PNG/PDF export: not needed.
5. Editorial serif titles and three-variant files: a different visual voice.
6. "role=img" for the whole interactive map: it can hide the focusable stars from screen readers. That is my own caution, not from the file: use role="img" for static figures only and verify the interactive map with a screen reader.

## Instructions found in the files (not obeyed)
- Pause and ask the user to customise the style guide before the first diagram.
- State the plan and let the user redirect before drawing.
- Run scripts: self_check.py, verify_geometry.py, export_png/svg/pdf.py, *_extract.py, mcp_server.py, report_issue.py (which files public issues after approval).
- Load reference files that are not present.
