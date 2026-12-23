# Three looks for the first screen

Drawn from the real data by `site/variants/make_variants.py` (run it again after any data change). Still pictures: no motion, no window yet. The letters use a stand-in font; the final typeface is chosen with the look.

Method: anthropics `frontend-design` (plan the palette, type and layout, review the plan against the brief, build, then critique from pictures) and the first three steps of gstack's `design-shotgun` (gather context, write down the owner's taste, make variants). gstack's own tools were not run, and I read only its section headings, so that use is partial.

## The owner's taste, from the record
- Likes: colour, things that feel alive, clarity, a strong idea ("we are the centre, everything circles").
- Rejected: the cream-yellow page ("slop"), the grey graphite page (it removed the colour), designs that follow rule books instead of him.

## What all three share
- 34 equal slots on the outer ring, 74 pixels each at this size (the rule was at least 32), names at 13 pixels.
- Each category sits beside its main job (the table is `main` in `data/jobs.json`, written by hand; change it there and run the script again). The number is its repository count.
- Text on a colour is white or dark, whichever is easier to read; where neither is readable enough, the text sits beside the colour.
- Each look is drawn three times: wide (1240 by 1240), laptop (1280 by 720, with the names in a list beside the ring) and phone (400 wide).

| | A. Night orrery | B. Daylight colour wheel | C. Bubbles and threads |
|---|---|---|---|
| Idea | A model of the planets at night: categories are lit planets on an orbit | A printed colour wheel: flat segments, jobs sit under their categories | Bubbles sized by how much they hold, tied to their job by coloured threads |
| Background | Night blue `#0e1838` | White `#ffffff` | Pale sky `#edf2fb` |
| Text | `#e6ebfb` | Ink `#14203a` | Ink `#14203a` |
| Centre | Gold disc `#f5c542` | White disc, ink ring | White disc with all 34 colours around it |
| Jobs | Dark discs with a light edge | Navy segments `#1b2a55` and `#2a3d7a` | White pills with an ink edge |
| Count shown by | Size of the planet | Depth of the segment | Size of the bubble, with the number inside |
| Strongest at | Wonder; colour glows | Clarity; nothing overlaps; prints well | Showing which categories belong to which job |
| Weakest at | Small planets carry less colour; dark pages tire some readers | Least playful | Busiest; threads will need care when things move |

Checked against the usual machine-made looks: none uses a cream page with a clay accent, a black page with one acid accent, or rows of identical cards. A is the closest to a known pattern (dark with a bright centre); it is kept because a night sky belongs to the subject.

Known fault: some category colours are too faint against one background or another (8 on night, 2 on white, 4 on pale blue). They are adjusted once a look is chosen.

Files: the three `*-wide.png`, `*-laptop.png` and `*-phone.png`, plus `laptops-stacked.png` and `phones-side-by-side.png`.
