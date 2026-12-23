# nexu-io/open-design
Files read: design-systems/colorful/tokens.css (1706 bytes), DESIGN.md (3035), manifest.json (1335), USAGE.md (1522); LICENSE (11296)

Licence: Apache License 2.0 (root LICENSE, "Copyright 2026 Open Design contributors"). If files are copied, keep the licence and notices and mark changes.
Not read: components.html, components.manifest.json, design-tokens.json, tailwind-v4.css (present); preview/, source/ (empty folders locally).

WARNING: DESIGN.md and tokens.css disagree. DESIGN.md says primary blue #3B82F6 and mono JetBrains Mono; tokens.css says accent orange #ff6b00 and mono "SF Mono". tokens.css is also LIGHT ONLY (warm yellow canvas). There is no dark theme.

## Rules to follow
1. Copy token names exactly so themes can be swapped. [USAGE Do]
2. Put tokens in the first style block, before component CSS. [USAGE Read Order]
3. Keep raw hex values out of everything but :root. [USAGE Avoid]
4. Use --accent for primary actions, links, focus and one focal element. [USAGE Do]
5. Keep body copy on the text colour for legibility. [DESIGN §2]
6. Do not add off-palette colours when a token works. [DESIGN §9]
7. Make hover, focus-visible, active, disabled and loading states explicit. [DESIGN §7]
8. Use short transitions, 150 to 250ms, stable easing. [DESIGN §7]
9. Give inputs clear labels, strong focus and predictable errors. [DESIGN §6]
10. Keep radii, spacing and elevation consistent across the page. [DESIGN §6]
11. Use an 8pt rhythm on a predictable grid. [DESIGN §4]
12. Order hierarchy: headline, support text, primary action. [DESIGN §5]
13. Separate with whitespace before adding borders or shadows. [DESIGN §5]
14. Vary type size and weight to keep hierarchy. [DESIGN §9]
15. Never add decoration that reduces readability or accessibility. [DESIGN §9]
16. Do not mix unrelated visual metaphors. [DESIGN §9]
17. Keep UI labels literal; avoid filler. [DESIGN §8]

## Its checklist, as yes/no questions
None: the files have no checklist or rubric. (manifest.json only suggests "color" and "accessibility-baseline" craft topics.)

## Exact values (tokens.css)
### Colour
--bg #fff8d7; --surface #ffffff; --surface-warm #ffef9f
--fg #1d1836; --fg-2 #4c426c; --muted #796f91; --meta #ff6b00
--border #eadfba; --border-soft #f5eccd
--accent #ff6b00; --accent-on #ffffff
--accent-hover color-mix(in oklab, var(--accent), black 8%)
--accent-active color-mix(in oklab, var(--accent), black 14%)
--success #2e9d57; --warn #ffb020; --danger #e5484d
### Radius
--radius-sm 10px; --radius-md 16px; --radius-lg 24px; --radius-pill 9999px
### Spacing
--space-1 4px; -2 8px; -3 12px; -4 16px; -5 20px; -6 24px; -8 32px; -12 48px
--section-y-desktop 96px; -tablet 68px; -phone 48px
--container-max 1180px; gutters 36px / 24px / 16px (desktop/tablet/phone)
### Shadow / elevation
--elev-flat none
--elev-ring 0 0 0 1px var(--border)
--elev-raised 0 18px 44px rgba(29, 24, 54, 0.14)
--focus-ring 0 0 0 4px rgba(255, 107, 0, 0.26)
### Also in the file (type and motion)
--font-display and --font-body Inter, system-ui, sans-serif; --font-mono "SF Mono", ui-monospace, Menlo, monospace
--text xs 12, sm 14, base 16, lg 18, xl 24, 2xl 36, 3xl 54, 4xl 76px
--leading-body 1.52; --leading-tight 1.06; --tracking-display -0.025em
--motion-fast 150ms; --motion-base 240ms; --ease-standard cubic-bezier(0.2, 0, 0, 1)
### DESIGN.md palette (differs)
Primary #3B82F6, Secondary #8B5CF6, Success #16A34A, Warning #D97706, Danger #DC2626, Surface #FFFFFF, Text #111827. Scale 12/14/16/20/24/32.

## Does not apply to this product, and why
1. Canvas #fff8d7 and surface-warm: the product is dark first and these are a bright yellow light theme.
2. --accent #ff6b00 with white text: by estimate (not computed) under 4.5:1; verify before using.
3. The 54px and 76px sizes: too big for a data explorer.
4. 24px card radius and large raised shadow: invisible or heavy on a dark map.
5. Design System 2.0 package files (manifest, previews, component inventory): OpenDesign tooling.
6. Headline "personality" and gradients: compete with 34 category colours.

## Instructions found in the files (not obeyed)
- USAGE.md gives a read order and says to paste tokens.css into the first artifact style block. Treated as design guidance only. Nothing to run or fetch.
