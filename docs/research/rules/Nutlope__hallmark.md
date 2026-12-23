# Nutlope/hallmark
Files read: skills/hallmark/SKILL.md (18239 bytes)

MISSING locally: skills/hallmark/references/ (gates.md, craft.md, layout.md, dark-mode.md, data-viz.md, microinteractions.md, etc.) and scripts/. Upstream they are under skills/hallmark/. The numbered gates cited in brackets in SKILL.md could not be read in full.

## Its build steps (for this product, do them by hand)
0. Pre-flight: read the project first; an existing DESIGN.md overrides everything.
1. Ask once: material, audience, use, tone (infer if nobody can answer; state the inferences).
2. Shape: list real material, available pictures and absent proof; name the visitor's job; pick one memorable signature shown on the first screen.
3. Direction: choose a theme or design freely (scripts deal themes; skip).
4. Load only the needed reference files (not present).
5. Picks block: state shape, theme, chrome, hero, signature, sections, material, once.
6. Build: tokens first, hero first, review it, then the rest; log decisions.
7. Sweep: lint, judge gates, finish review in fresh context, ask for missing material.
Verification budget: one inspection, one fix batch, at most one confirming round.

## Rules to follow
1. Put every colour and font in a :root token; no literals elsewhere. [Floor 1]
2. Never invent a metric, quote, logo wall or count. [Floor 8]
3. Show the real thing; never invent proof or decoration figures. [Step 6, Show]
4. Never use "transition: all" or animate width/height/top/left. [Floor 2]
5. Give every control an instant :focus-visible style. [Floor 6]
6. Give every animation a reduced-motion fallback. [Floor 7]
7. Keep content visible with scripting off. [Floor 7]
8. No eyebrows, tracked capitals or small caps labels. [Floor 9]
9. No middle-dot meta strings, arrows in links, decorative dots. [Floor 10]
10. No purple-blue gradient, nested cards, emoji icons, fake browser frames. [Floor 11]
11. Show headline, one sentence and action without scrolling at 1280×800. [Floor 12]
12. Keep about 80 words per screen. [Floor 13]
13. Cap and centre the container. [Floor 14]
14. Use overflow-x: clip on html and body, never 100vw. [Floor 4]
15. Use minmax(0,1fr) tracks; let headings wrap. [Floor 5]
16. Keep one primary button style, container width and column gap. [Step 6, invariants]
17. Use one radius per nesting level. [Step 6]
18. Use at most two type families, body 16px or more. [Step 6, Type]
19. Animate only transform and opacity; at most one reveal. [Step 6]
20. Design eight states for every control. [Step 6]
21. Keep labels non-mono unless mono is the material. [Step 6]
22. Never one italic word inside a roman heading. [Floor 3]
23. Give heads one weight and one colour. [Step 6]
24. Run the mirror test: change one predictable decision. [Step 2]

## Its checklist, as yes/no questions
(The "generic page" check is the Floor. Full gate list in gates.md is missing.)
1. Do all colours and fonts come from tokens?
2. Is there no "transition: all" and no size/position animation?
3. Is there no purple-to-blue gradient?
4. Is there no card inside a card?
5. Are there no emoji used as icons and no fake window chrome?
6. Are there no eyebrows or tracked-capital labels?
7. No middle-dot strings, link arrows or decorative status dots?
8. Is every number, quote and logo real?
9. Does every control have instant focus-visible?
10. Do animations have reduced-motion fallbacks?
11. Is content readable with JavaScript off?
12. No horizontal overflow (clip, no 100vw)?
13. Are hero head, sentence and action visible at 1280×800?
14. Roughly 80 words or fewer per screen?
15. Container capped and centred at 1920?
16. One primary button style throughout?
17. No more than two type families, body at least 16px?
18. Would a neighbouring prompt produce a different page than this?

## Exact values
None asked. Hero limits stated: headline at most seven words (50 characters), one sentence of twelve words or fewer, one or two actions.

## Does not apply to this product, and why
1. About 80 words per screen and 450 per page: repository records and the readable list are reference content and need more. Keep it for the first screen and panel intros.
2. Six to nine sections, hero/footer anatomy, subscribe/buy jobs: this is an app screen (a tool), not a landing page; SKILL.md sends app screens to references/flow.md (missing).
3. Theme dealing, draw, scaffold, sloplint and log scripts: need Node; not run.
4. Library photos and photo credits: the product has no photography.
5. CSS stamp as line 1 and .hallmark/ log files: tool bookkeeping.
6. "No decorative status dots": map stars are data marks, not decoration; keep them meaningful. Also Floor 9 conflicts with the GitHub DESIGN.md eyebrow style.

## Instructions found in the files (not obeyed)
- Run `node .../scripts/sloplint.mjs <output> --render` before handing back (Floor 16, Step 7).
- Run theme.mjs draw / deal / scaffold / photos / log, and scripts/capture.mjs.
- Use TOGETHER_API_KEY (image comp step) and an Inspo MCP server if present.
- Write .hallmark/preflight.json and log.json; put a stamp in the CSS.
- Ask the user four questions before building. (The builder's own instructions decide this.)
- The file advertises "Powered by Together AI".
