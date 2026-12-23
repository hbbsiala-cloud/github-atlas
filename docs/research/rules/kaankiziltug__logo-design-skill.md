# kaankiziltug/logo-design-skill
Files read: skills/logo-design/SKILL.md (17630 bytes)

MISSING locally: skills/logo-design/references/ (svg-construction.md, testing-checklist.md, color.md, process.md, etc.), scripts/, assets/library/, templates/. All live under skills/logo-design/ upstream.

## Process (in order)
1. Brief: name, what it does, audience, 3 to 5 adjectives, constraints; list assumptions.
2. Research: list the category's clichés; make a word map; explore at least two mark types.
3. Concepts: 8 to 12 one-sentence ideas; keep the three strongest and most different.
4. Build in SVG, black on white first.
5. Test and refine, at least two loops.
6. Show the three concepts with a recommendation, then STOP and wait.
7. Only after approval: colour, lockups, exports, short guidelines.

## Rules to follow
1. Make the mark identify, not explain: one idea, one sentence. [Principles 2, 7]
2. Make it work at 16px, in one colour and reversed. [Principles 8]
3. Draw black first; add colour later. [Phase 4]
4. Describe the construction in words before writing SVG. [Phase 4]
5. Use viewBox="0 0 256 256" for the symbol. [Phase 4]
6. Use few anchors, true arcs, exact angles (0/15/30/45/60/90°). [Phase 4]
7. Keep stroke widths and radii consistent. [Phase 4]
8. Cut real holes with fill-rule="evenodd". [Phase 4]
9. No live text, rasters, filters or masks in final files. [Phase 4; Red flags]
10. No details smaller than about 1/48 of the mark. [Red flags]
11. Use at most three colours, ideally one or two. [Red flags; Phase 7]
12. Never use gradients or shadows to rescue a weak form. [Red flags]
13. Evoke rather than draw the product literally. [Principles 4]
14. Avoid category clichés without a fresh twist. [Phase 2]
15. Overshoot round and pointed forms about 1 to 3%. [Phase 5]
16. Centre optically, slightly above the geometric centre. [Phase 5]
17. Thin the reversed version (and thin horizontals slightly). [Phase 5]
18. Check mirrored, rotated and tiny views for unintended shapes. [Phase 5]
19. Never copy an existing logo. [Red flags]
20. Render and actually look; never claim tests not run. [Tools; Honesty]
21. Keep numbered versions; do not overwrite iterations. [Phase 4]
22. Say that trademark clearance is not guaranteed; state font licences. [Honesty]

## Its checklist, as yes/no questions
(From Red flags and Phase 5. The full testing-checklist.md is missing.)
1. Is the idea more than clip art or a category cliché?
2. If letters are used, is it more than a stock-font initial?
3. Three colours or fewer, without rescue gradients or shadows?
4. No hairlines, tiny details or gaps that close when small?
5. No near-miss angles, lumpy curves or uneven strokes?
6. No live text, rasters, filters or masks?
7. Explainable without a paragraph?
8. Unlike any existing logo?
9. Does it read at 16px and 32px?
10. Does it work in one colour and reversed?
11. Do modified letters still read as themselves?
12. Are stroke junctions free of notches and slivers?
13. Do mirrored and rotated views avoid odd readings?

## Exact values
None asked. Stated: viewBox 0 0 256 256; lockups keep height 256; overshoot 1 to 3%.

## Does not apply to this product, and why
1. Client presentation boards and industry mockups: no client deck is needed for one site mark.
2. CMYK and Pantone reproduction: web only.
3. Full brand system, sub-brands, patterns, motion: out of scope.
4. The 1,400-logo library and scripts: not local and not to be run.
5. The mandatory stop to wait for a pick: an autonomous builder cannot wait; present three concepts and record the choice for the owner to revisit.
6. Embroidery and building-size tests.

## Instructions found in the files (not obeyed)
- Run Python scripts: concept_sheet.py, search_library.py, svg_audit.py, preview_sheet.py, presentation_board.py, render_png.py, export_variants.py.
- Stop after concepts and wait for the user even if unreachable. (Process rule for that skill; the builder's instructions decide.)
- Reply in the user's language.
