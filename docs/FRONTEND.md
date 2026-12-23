# Front end

- `site/src/index.html` the shell: header, the seven views, footer, phone bar, two dialogs.
- `site/src/styles.css` every style, one definition per rule.
- `site/src/app.js` plain JavaScript. Data values reach HTML only through `esc()`, links through `okLink()`, colours through `hex()`. Look-ups keyed by data use `Map` or `Object.hasOwn`.
- `site/src/icons.svg` the Lucide icons in use. `site/fonts/` IBM Plex.
- `pipeline/build.py` joins them into `site/dist/index.html` and embeds the data.

Routes are hash links: `#feed`, `#explore`, `#picks`, `#map`, `#for-ai`, `#built-with`, `#about`, and `#p-owner-name` for a repository page. No element may carry one of those ids.

Two homes: the public site (owner pictures, thumbnails, sharing through GitHub issues) and the Claude page (no outside requests, a shared store for notes). `HOSTED` in `app.js` tells them apart.

To look at it: `sh init.sh`, then open `site/dist/index.html`. Check dark, light, a repository page, and a narrow window.
