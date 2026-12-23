# Design rules

Source of truth for values: `site/src/styles.css`. Measured by `pipeline/contrast.py` on every build.

- **Colour.** Graphite page, surface and raised surface; one cyan accent; green, blue, amber and red only for meaning (good, information, warning, danger). Category colour appears as a dot, on the map and in the generated owner pattern.
- **Type.** IBM Plex Sans 14 pixels for text; IBM Plex Mono for `owner/repo` names, numbers and dates. Sentence case everywhere.
- **Corners.** 4 pixels for tags, 6 for controls and avatars, 8 for rows and panels, 12 for the dialog. Nothing is a pill.
- **Icons.** Lucide, 16 pixels, 1.5 stroke, always beside text or with a spoken label. Never GitHub's own mark.
- **Density.** Rows by default, 48 pixels high. Cards are a choice, not the default.
- **Targets.** 32 pixels with a mouse, 44 on touch screens.
- **Words.** Say what changed. No slogans. Use `GLOSSARY.md`.
- **Never.** A second layer of overriding styles; `!important` outside the four listed uses; a hard-coded year; a colour pair that was not measured.

Taken from: heydamir/unslop (CC BY 4.0), Leonxlnx/taste-skill, abdiraimov-otabek/dashboard-design-skill, addyosmani/agent-skills (accessibility).
