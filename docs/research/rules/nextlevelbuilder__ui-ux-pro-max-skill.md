# nextlevelbuilder/ui-ux-pro-max-skill
Files read: .claude/skills/ui-ux-pro-max/SKILL.md (18728 bytes), data/colors.csv (38488), data/motion.csv (22306), data/typography.csv (49997)

CSVs present locally (.claude/skills/ui-ux-pro-max/data/): colors.csv (194 rows), motion.csv (20 rows), typography.csv (74 rows). Only these three.

MISSING locally: ux-guidelines.csv, charts.csv, references/quick-reference.md, references/pro-rules.md, scripts/.
Upstream they live at .claude/skills/ui-ux-pro-max/data/ and .../references/ (also under src/ui-ux-pro-max/data/). So NO ux-guideline rows and NO chart rows could be read.

"Line" below is the line number in the CSV file (header is line 1; the row's own "No" column is line minus 1).

## Rules to follow
(From SKILL.md only.)
1. Keep text contrast at least 4.5:1. [Priority 1 Accessibility]
2. Make everything work by keyboard; never remove focus rings. [1]
3. Label icon-only buttons; give images alt text. [1]
4. Make targets at least 44×44px with 8px spacing. [2 Touch]
5. Never rely on hover alone to reveal things. [2]
6. Show loading feedback; avoid instant 0ms state changes. [2]
7. Lazy-load, reserve space, keep layout shift under 0.1. [3 Performance]
8. Use one consistent style; SVG icons, never emoji. [4 Style]
9. Design mobile first; no horizontal scroll; never disable zoom. [5 Layout]
10. Use 16px base text, 1.5 line height, never under 12px. [6 Type]
11. Use semantic colour tokens, not raw hex in components. [6]
12. Avoid grey-on-grey text. [6]
13. Make motion convey meaning and keep spatial continuity. [7 Animation]
14. Vary timing by context; never animate width or height. [7]
15. Always provide a reduced-motion version. [7]
16. Make "back" predictable and every view deep-linkable. [9 Navigation]
17. Avoid overloaded navigation. [9]
18. Give charts legends and tooltips; never colour alone. [10 Charts]
19. Virtualise long lists and debounce frequent events. [Tips: performance]
20. Reveal detail progressively; do not overwhelm up front. [8 Forms]

## Its checklist, as yes/no questions
(From the priority table. The canonical pre-delivery checklist, references/pro-rules.md, is missing and is scoped to native apps.)
1. Is all text at 4.5:1 or better, in both themes?
2. Can every action be done by keyboard with visible focus?
3. Do icon-only controls have labels?
4. Are targets 44×44px with 8px spacing?
5. Does everything work without hover?
6. Is layout shift under 0.1?
7. No horizontal scroll, and zoom allowed?
8. Body 16px, nothing under 12px?
9. Does motion respect reduced-motion?
10. Does back behave predictably, and do views have their own URLs?
11. Is meaning never carried by colour alone?

## Exact values

### 15 ux-guideline rows: NOT AVAILABLE
ux-guidelines.csv was not copied. Rules 1 to 18 above are the closest substitute. They are NOT CSV rows; do not cite row numbers for them.
### Chart rows: NOT AVAILABLE (charts.csv missing).

### Colour candidates (colors.csv). Contrast ratios computed from the CSV hex values.
Line 82, "Developer Tool / IDE" (note: code dark + run green) — recommended base
- Primary #1E293B, On Primary #FFFFFF, Secondary #334155, On Secondary #FFFFFF
- Accent #22C55E, On Accent #0F172A, Background #0F172A, Foreground #F8FAFC
- Card #1B2336, Card Foreground #F8FAFC, Muted #272F42, Muted Foreground #94A3B8
- Border #475569, Destructive #EF4444, On Destructive #000000, Ring #FFFFFF
- Contrast: text/bg 17.06; muted text/bg 6.96, /card 6.11, /muted 5.21; accent/bg 7.83; border/bg 2.36

Line 84, "Space Tech / Aerospace" (star white + launch blue) — best night sky
- Primary #F8FAFC, On Primary #0F172A, Secondary #94A3B8, On Secondary #0F172A
- Accent #3B82F6, On Accent #000000, Background #0B0B10, Foreground #F8FAFC
- Card #1E1E23, Card Foreground #F8FAFC, Muted #232328, Muted Foreground #94A3B8
- Border #1E293B, Destructive #EF4444, On Destructive #000000, Ring #F8FAFC
- Contrast: text/bg 18.77; muted/bg 7.66, /card 6.47, /muted 6.1; accent/bg 5.34; border/bg 1.34 (too faint for control edges)

Line 195, "Earth Observation / Satellite Imagery Viewer" (dark grey, not pure black; amber selection) — softest on the eyes
- Primary #38BDF8, On Primary #0F172A, Secondary #94A3B8, On Secondary #0F172A
- Accent #FBBF24, On Accent #000000, Background #111318, Foreground #E5E7EB
- Card #1A1D24, Card Foreground #E5E7EB, Muted #23272F, Muted Foreground #A1A1AA
- Border #2E333D, Destructive #F87171, On Destructive #000000, Ring #38BDF8
- Contrast: text/bg 15.01; muted/bg 7.25, /card 6.58, /muted 5.84; accent/bg 11.13; border/bg 1.47

All three rows are dark only. No light-theme values were taken for them.

### Type candidates (typography.csv)
Line 10, "Developer Mono": heading JetBrains Mono, body IBM Plex Sans. "Developer tools, documentation, code editors".
- https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap
Line 4, "Tech Startup": heading Space Grotesk, body DM Sans. For developer tools, AI products.
- https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap
Line 49, "Accessibility First": Atkinson Hyperlegible for heading and body; built for legibility.
- https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap
(Reserve: line 32, IBM Plex Sans for both; noted as good for data.)
Font licences were not checked (google-font-licenses.json is not local).

### Motion rows (motion.csv). Snippets are GSAP; for plain JS keep the timings, not the library.
Line 2, Hover, Subtle: 150-200ms, power1.out; y -1px, opacity 0.9, 0.15s. Move under 2px; never animate width/height/margin.
Line 5, Scroll Reveal, Subtle: 300-400ms, power1.out; opacity 0, y 12px, 0.35s, start "top 90%". Never leave content invisible without a no-JS fallback.
Line 8, Stagger List, Subtle: 250-350ms, power1.out; y 8px, 0.3s, stagger 0.03s (0.02-0.04; never over 0.1). Only animate mounted items.
Line 11, Page Transition, Subtle: 200-300ms, power1.inOut; fade 0.2s out, 0.2s in. Exit no longer than about 250ms; do not block navigation.
Line 13, Page Transition, Complex (optional for zooming into a star): 500-800ms, expo.inOut; shared element, 0.6s. One element pair per navigation.
Line 16, Loading/Skeleton, Subtle: 1200-1600ms loop, sine.inOut; 1.4s gradient sweep. Stop when offscreen or tab hidden.
Line 19, Ambient, Subtle: 3-6s cycle, 1 layer, sine.inOut; scale 1.06, opacity 0.92, 3.5s; static state scale 1, opacity 0.78. Needs a user off switch, reduced-motion and hidden/offscreen pause; at most 2ms per frame.
Line 21, Ambient, Complex (nebula backdrop): max 3 layers; 4-8s/rev + 20-30s drift + about 12s pulse; max 2.5ms per frame; group particles with size/opacity falloff, not uniform random dots. For eye comfort prefer line 19.

## Does not apply to this product, and why
1. The --stack searches and 23 stacks: the product is plain HTML/CSS/JS.
2. Native app rules (safe areas, bottom nav ≤5): this is a website. The 11 jobs are map nodes, not a bottom bar.
3. GSAP snippets and React/Vue notes: no framework.
4. Design dials, --persist and token export: they need the Python scripts, which are not to be run.
5. Scroll pinning and parallax rows: the map navigates by zoom, not page scroll; parallax risks motion sickness.
6. Form guidelines: there are almost no forms (search and filters only).

## Instructions found in the files (not obeyed)
- SKILL.md tells the AI to run `python scripts/search.py ...` (design-system, domain, stack searches, --persist, --tokens) and to ask the user about the stack. Not run.
- SKILL.md says to read references/quick-reference.md and pro-rules.md (not present).
- motion.csv contains JavaScript snippets; read as data only.
