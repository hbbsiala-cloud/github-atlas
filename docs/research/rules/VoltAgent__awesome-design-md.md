# VoltAgent/awesome-design-md
Files read: design-md/github/DESIGN.md (39921 bytes)

Note: this file is a third-party analysis of GitHub's signed-out MARKETING site (dark pages are pure black), not GitHub's in-app Primer theme.
Its front matter says: keep the `analyzedBy: getdesign.md` and `license` (https://getdesign.md/license) lines when copying or sharing the file.

## Format to copy: section headings in order
Front matter (YAML) first, keys in order: version, name, analyzedBy, license, (comment), description, colors, typography, rounded, spacing, components.
Then:
1. `## Overview` (ends with a bold "Key Characteristics:" list)
2. `## Colors`
   - `### Brand & Accent`
   - `### Surface`
   - `### Text`
   - `### Semantic`
3. `## Typography`
   - `### Font Family`
   - `### Hierarchy`
   - `### Principles`
   - `### Note on Font Substitutes`
4. `## Layout`
   - `### Spacing System`
   - `### Grid & Container`
   - `### Whitespace Philosophy`
   - `### Responsive Strategy`, with `#### Breakpoints`, `#### Touch Targets`, `#### Collapsing Strategy`, `#### Image Behavior`
5. `## Elevation & Depth`
   - `### Decorative Depth`
6. `## Shapes`
   - `### Border Radius Scale`
   - `### Photography Geometry`
7. `## Components`
   - `### Buttons`
   - `### Cards & Containers`
   - `### Inputs & Forms`
   - `### Navigation`
   - `### Signature Components`
8. `## Do's and Don'ts`
   - `### Do`
   - `### Don't`

## Rules to follow
(GitHub's own design rules. "Adapt" marks where this product differs.)
1. Define every colour, type style, radius and space as a named token; components refer to tokens. [front matter]
2. Give each page one theme; do not mix light and dark. [Don't] (Adapt: the product switches the whole page.)
3. Use one saturated green for the single main action. [Do; Colors]
4. Keep secondary actions as translucent grey with a 1px border. [Do]
5. Use blue only for inline links and chevrons, never buttons. [Don't]
6. Get depth from hairlines and translucent fills, not drop shadows. [Elevation; Don't]
7. Do not colour headlines; let the accent carry emphasis. [Don't]
8. Keep headline weight 400 to 480; never above 600. [Principles; Don't]
9. Use muted grey-green for body copy so headlines and numbers stand out. [Principles]
10. Set numbers, labels and other machine-like text in monospace. [Principles]
11. Round only controls and tiles; keep cells and bands square. [Don't]
12. Separate cells with shared 1px borders rather than gaps between cards. [Do; Grid]
13. Put space inside cells, not between them. [Whitespace]
14. Keep decorative colours out of buttons and text. [Don't]
15. Stack grids to one column on narrow screens, keeping borders. [Collapsing]

## Its checklist, as yes/no questions
(From Do's and Don'ts; the file has no other checklist.)
1. Is there exactly one green primary action per hero/banner?
2. Is the secondary button a translucent grey with a 1px hairline?
3. Do cells share 1px borders instead of floating apart?
4. Are statistics in large monospace numerals in the accent colour?
5. Do section headlines carry an uppercase mono label with a block cursor? (conflicts with hallmark, see below)
6. Are cards free of drop shadows?
7. Are headlines uncoloured (ink or inverse ink)?
8. Are cells and bands square-cornered?
9. Is blue absent from buttons?
10. Are headlines no heavier than 480?
11. Does the page keep a single theme throughout?
12. Are decorative colours kept out of buttons and text?

## Exact values

### Colours: light (role)
- primary #08872b (main action, stat numbers); on-primary #ffffff; primary-deep #0d6731 (check icons, footer rule)
- primary-wash #ebf9f4 (icon tiles); link #0055d5
- canvas #ffffff; surface-soft #f2f5f3 (bands, footer); surface-pill #f9fbf9; grid-line #e7ebe9
- control-fill #f0f0f0; control-fill-soft #e4e7e5; control-fill-tier #d6d8d6
- hairline #d2d9d4; hairline-soft #e4ebe6; hairline-strong #b6bfb8 (search field border)
- ink #000000 (headlines, labels); ink-body #1f2328 (default text); ink-muted #58635b (descriptions)
- info-wash #deebf4

### Colours: dark (role)
- surface-dark #000000 (canvas); surface-dark-raised #0f1511 (banner, footer); control-fill-dark #1f1f1f
- hairline-dark #191f1b (grid lines); hairline-dark-strong #353d37 (search, round buttons)
- ink-inverse #ffffff (headlines, links); ink-inverse-soft #f0f6fc (default text); ink-inverse-muted #a4aea6 (body copy)
- primary-bright #5fed83 (dark accents, icons); quote-green #23ea57; primary-wash-dark #0d3024; link-dark #a2daff
- The green button #08872b with white text is the same in both themes.

### Type scale (size / weight / line height / letter spacing)
Fonts: Mona Sans (text), Mona Sans Mono (stats, labels). Substitutes named for the mono: JetBrains Mono or IBM Plex Mono.
- display-hero 56px/440/61.6px/0
- heading-xl 40/460/48/0; heading-section 40/400/48/0
- heading-lg 34/460/44.2/0; quote-lg 32/480/43.2/0; quote-mono (mono) 32/425/48/-0.64px
- stat-lg (mono) 34/400/44.2/0; stat-md (mono) 28/400/37.8/0
- heading-md 28/480/37.8/0; heading-platform 28/400/37.8/0; price 28/400/37.8/0.24px
- heading-sm 22/480/30.8/0; story-title 22/400/30.8/0
- table-group 20/500/26/0; heading-xs 20/400/26/0
- body-lg 18/400/27/0.18px; body 16/400/24/0.24px; body-strong 16/550/20.8/0
- button-lg 16/500/24/0.16px; button-sm 14/500/21/0.21px; nav-link 14/400/21/0.24px; body-sm 14/400/21/0.21px
- eyebrow-mono 14/400/21/0.21px; label-mono 14/480/21/0; caption-mono 12/500/18/0

### Spacing
xxs 4, xs 8, sm 12, md 16, lg 24, xl 32, xxl 64, section 96 (px). 8px-based.
Container 1184px (1280px on pricing and dark pages).
Breakpoints: 1280+ wide; 1012 header collapses; 768 three columns drop; 544 single column.
Button heights: 43px primary, 32px compact. Search field 36px. Header 68px.

### Corner radii
none 0; xs 4px (key hint); md 6px (buttons, search, select); lg 8px (cards, form); xl 12px (icon tiles); xxl 24px (nav triggers); full 9999px.

### Depth
- Level 0: flat with hairline borders (cells, cards)
- Level 1: translucent overlay fill (secondary buttons, form)
- Level 2: 2px coloured top rule (footer; 1px on the recommended strip)
- Decorative depth is texture (graph-paper lines, dotted glow on dark), not shadow.

### Do / Don't list
Do: green primary for the one main action; pair it with the grey secondary; frame content in bordered cells; mono green statistics; uppercase eyebrow label with green cursor; screenshots in graph-paper trays; close pages with a footer with 2px green rule; round arrow button as the only action on cards.
Don't: drop shadows; coloured headlines; rounded cells/bands; blue buttons; headlines above 480; light and dark mixed on one page; decorative colours in buttons or text.

## Does not apply to this product, and why
1. Pricing tiers, compare table, signup form, logo marquee, testimonials: the product sells nothing and must not show invented proof.
2. Screenshot trays and graph-paper bands: the first screen is a sky map, not product shots.
3. 56px hero and 64px cell padding: a data explorer needs denser sizes.
4. "Depth without shadow" and square cells are a style choice; map panels may need separation.
5. Green as the only accent: the 34 categories each need their own colour; keep green for actions only.
6. Uppercase eyebrow labels and block cursors clash with hallmark's ban on eyebrows; the builder must pick one (recommend hallmark's).

Also check: several touch targets here are 32px, below the 44px minimum in ui-ux-pro-max.

## Instructions found in the files (not obeyed)
- Only the licence note: keep the analyzedBy and license lines when copying. It is a licence condition, not a command to run anything.
