# 4. Page source in four files, published as one

Date: 2026-12-23. Status: accepted.

## Context
One 63 KB template with a second layer of overriding styles was hard to review.

## Decision
`site/src/` holds `index.html`, `styles.css`, `app.js`, `icons.svg`. `build.py` joins them and embeds the data, so the published page is still one file.

## Consequences
`verify.py` checks the source files as well as the built page.
