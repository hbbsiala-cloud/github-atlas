---
version: 3
name: Center of Gravity
description: A night sky you travel through to find AI repositories on GitHub. Dark by default and easy on the eyes, with a gold centre and one colour for each of the 34 categories.
colors: page, surface, raised, line, edge, text, mute, accent, on-accent, sun, on-sun, good, info, warn, bad, plus two shades per category (dark page, light page)
typography: IBM Plex Sans for everything read, IBM Plex Mono for repository names and numbers
rounded: 4, 6, 8, 12 pixels; circles for everything in the sky
spacing: steps of 4 pixels
components: sky, centre, job, moon, planet, star, guide, trail, row, record
---

# Design

This file follows the section order of `design-md/github/DESIGN.md` in VoltAgent/awesome-design-md (format copied; the content is ours). Every value here is a token in `site/src/styles.css`; `pipeline/contrast.py` measures the pairs on every build and stops the build if one fails. Where a rule comes from a repository, its name is in brackets and the rule sheet is in `docs/research/rules/`.

## Overview

The visitor stands in the centre. Jobs circle the centre, categories circle a job, repositories circle a category. Entering something makes it the new centre; the trail above the list shows the way back. The sky is a picture for the pointer. The list beside it is the real content and holds everything the sky shows, and more.

The owner's words that set the direction: "we are the center of gravity… everything is circling. With all the colors", "like in the stars… they put the cursor and they enter and they go back", "handy, clear, not a lot of windows", and "the community is with screens, so the colors and the content have to be friendly".

**Key Characteristics:**
- One sky, no stacked windows. A repository's record opens in the list column.
- Dark by default, following the visitor's system setting if it asks for light. Never pure black, never pure white [ui-ux-pro-max, colors.csv line 195: dark grey rather than black, amber for selection].
- One warm colour (gold) for the centre only. One cool colour (sky blue) for links, focus and the main button. All other colour belongs to the 34 categories.
- Text never sits on a category colour. Names sit beside the colour.
- Nothing depends on the drawing: with JavaScript off the page shows the jobs and categories as plain text [hallmark floor 7; diagram-design 17].

## Colors

### Brand & Accent
| Token | Dark | Light | Used for |
|---|---|---|---|
| `--sun` | #fbbf24 | #fbbf24 | The centre at home and on a job; the dot in the mark |
| `--on-sun` | #1a1403 | #1a1403 | Text on the centre, and its edge on the light page |
| `--accent` | #7cc4fa | #1f4fbf | Links, focus ring, the main button, the item under the pointer |
| `--on-accent` | #06223a | #ffffff | Text on the main button |

### Surface
| Token | Dark | Light | Used for |
|---|---|---|---|
| `--page` | #0e1428 | #f3f5fa | The page and the sky |
| `--surface` | #151c36 | #ffffff | Header, boxes in a record |
| `--raised` | #1d2646 | #e8ecf5 | Job discs, a row under the pointer |
| `--line` | #2c3761 | #d2d9e8 | Hairlines and orbit lines (decoration, not a control edge) |
| `--edge` | #7682b3 | #6b7594 | Edges of controls (measured 4.88 dark, 4.18 light; needs 3) |

### Text
| Token | Dark | Light | Measured on page (needs 4.5) |
|---|---|---|---|
| `--text` | #e6e9f5 | #18203a | 15.08 dark, 14.73 light |
| `--mute` | #a4adc9 | #535d7a | 8.17 dark, 5.98 light |

### Semantic
`--good`, `--info`, `--warn`, `--bad` mark what people say and the security check, always with a word beside the colour [agent-skills: colour is never the only signal]. Each category keeps its own hue; the build moves its lightness until it stands out from the page and from the surface at 3 to 1 in each theme (`pipeline/colour.py`). Measured today: all 34 pass, lowest 3.11.

## Typography

### Font Family
IBM Plex Sans (text) and IBM Plex Mono (repository names, numbers). Both are shipped with the site; nothing is fetched from a font service. [ui-ux-pro-max, typography.csv line 32 names IBM Plex Sans as good for data; line 10 pairs it with a mono face for developer tools. hallmark: at most two families.]

### Hierarchy
| Role | Size | Weight |
|---|---|---|
| Place title in the guide | 26 px (22 on phones) | 600 |
| Lead sentence | 16 px | 400, muted |
| Row title | 16 px | 600 |
| Row description, trail, group heading | 14 px | 400 or 600 |
| Labels in the sky | 12 to 13.5 px, scaling with the sky | 500 |
| Status line and tags | 12 px | 400 to 500 |

### Principles
- Body text is 16 px with a line height of 1.5; nothing is smaller than 12 px [ui-ux-pro-max rule 10].
- Headings have one weight and one colour, and are never coloured [hallmark 23; GitHub file rule 7].
- No capital-letter labels with wide spacing above headings, no dots between facts, no arrows in links [hallmark floors 9 and 10]. This is where we follow hallmark against the GitHub file, which uses such labels.
- Machine-like text (owner/name, counts, versions) is mono [GitHub file rule 10].

### Note on Font Substitutes
If the font files fail to load the page falls back to the system sans and mono faces. The layout does not depend on exact letter widths.

## Layout

### Spacing System
Steps of 4 px: 4, 8, 12, 16, 20, 24, 32, 48. Inside the sky all sizes and positions are fractions of the sky's width, so the picture keeps its proportions.

### Grid & Container
A centred container, at most 1240 px wide. Two columns on wide screens: the sky (as large as the window's height allows, and it stays in view) and the guide (at most 460 px). Space sits inside rows, and rows share one hairline rather than floating as separate cards [GitHub file rules 12 and 13].

### Whitespace Philosophy
The sky is mostly empty on purpose: at most 11 named things at home, at most 8 around any other centre [diagram-design: few nodes per view]. Home has 11 jobs, two more than that rule's limit of nine; they are grouped into three named families so the eye meets three things first [impeccable: group beyond four options].

### Responsive Strategy
#### Breakpoints
- 900 px and wider: sky and guide side by side.
- Narrower: sky on top (at most 440 px), guide under it. Job names leave the sky when it is narrower than 520 px; the list carries them.
#### Touch Targets
List rows are at least 44 px high. Buttons are 32 px with a mouse and 44 px on touch screens. The small category dots on the home sky are below 24 px; the same category is always a full-size row in the list [agent-skills: an equal control on the same page].
#### Collapsing Strategy
Nothing is hidden on phones except labels inside the sky. The page never scrolls sideways.
#### Image Behavior
The only images are owner avatars and video thumbnails in a record; they load when shown and have fixed sizes so the page does not jump.

## Elevation & Depth
Depth comes from hairlines and from one step of background colour (page, surface, raised). There are no drop shadows [GitHub file rule 6; open-design: no decoration that hurts reading].

### Decorative Depth
One layer of small stars turns very slowly behind the sky (one turn in five minutes). It can be stopped with the button under the sky, the choice is remembered, and it does not run for visitors who ask their device for less motion [ui-ux-pro-max motion.csv line 19: one ambient layer with an off switch; emilkowalski: reduced motion keeps opacity only]. Things that can be clicked never drift.

## Shapes

### Border Radius Scale
4 px (tags), 6 px (buttons, inputs), 8 px (boxes), 12 px (large boxes). Everything in the sky is a circle. One radius per level of nesting [hallmark 17].

### Photography Geometry
No photographs. The mark is one idea: a centre, an orbit open on one side, and one body in the gap. It works in one colour, reversed, and at 16 px (`docs/design/mark/`) [logo-design-skill].

## Components

### Buttons
One main button style (accent fill) for "Open on GitHub". Other buttons are outlined. A pressed or current button shows the accent on its edge and text. Hover and focus changes are instant; there is no hover motion [emilkowalski 20].

### Cards & Containers
Rows in a list separated by hairlines. Boxes only inside a record (security check, what people say). Never a box inside a box [hallmark].

### Inputs & Forms
One search box in the header, with the `/` key as a shortcut. Three filter buttons in a category.

### Navigation
Header: Map, List, Picks, For your AI, About. On the map: the trail (Center of Gravity / job / category / repository), the centre (click to go back one step), the Escape key, and the browser's Back button all go the same way. Every place has its own link.

### Signature Components
- **Centre:** gold at home and on a job; on a category or repository it takes that category's colour as a ring. It also reads out the name of whatever is under the pointer.
- **Job:** a disc with an icon (Lucide) and its name under it.
- **Moon:** a small dot in a category's colour on the outer orbit, beside its job. Size follows the number of repositories.
- **Planet:** a category around a job, sized by its number of repositories.
- **Star:** a repository around a category, sized by its GitHub stars. Small still dots stand for the repositories not named in the sky.
- **Motion when you enter:** the new things appear from the centre in under a third of a second, a few at a time; going back they come from outside. Keyboard moves and the first view do not animate [emilkowalski rules 2, 5, 11, 15].

## Do's and Don'ts

### Do
- Keep every colour, font and radius as a token; measure every pair on every build.
- Put the name beside a colour, never on it.
- Give every place a link, a trail and a plain-text twin in the list.
- Animate only position (transform) and opacity.

### Don't
- Don't add a second warm colour, a gradient or a shadow.
- Don't let anything clickable move on its own.
- Don't invent a number: every count on the page comes from the data files [hallmark floor 8].
- Don't open a window on top of the sky.
