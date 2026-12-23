# 6. Centre of gravity replaces the graphite feed

Date: 2026-12-23. Status: accepted. Replaces decision 1.

## Context
The owner said the social additions went too far and the redesigns removed what he liked. He restated the first goal: one clear place for AI on GitHub, with us in the centre, jobs and categories circling in colour, and a window showing everything related to what is picked.

## Decision
The first screen becomes the centre with two rings: 11 jobs inside, 34 categories outside, each category next to the job it serves most. Everything that can be picked opens a window. Feed, follow and notes are hidden, not removed. The name shown is "Center of Gravity". Colour returns to the whole page; the look is chosen by the owner from three variants. The full design is `docs/design/centre-of-gravity.md`.

## Consequences
`docs/DESIGN.md` and `docs/PERSONA.md` describe the graphite look and are rewritten once the owner has chosen a variant. The row list stays as a second way in. Build work happens on the branch `centre-of-gravity`, so the public site does not change until the new first screen is verified.
