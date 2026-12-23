#!/usr/bin/env python3
"""Measure the contrast of every colour pair the page uses, straight from site/src/styles.css.
Writes data/quality.json and exits 1 if any pair is below what it needs
(4.5 for text, 3 for control borders and the focus ring: WCAG 2.2). Usage: python3 pipeline/contrast.py"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from colour import ratio as exact, themes, category_shades
T = themes(); light, dark = T["light"], T["dark"]
ratio = lambda a, b: int(exact(a, b) * 100) / 100      # cut, never rounded up
PAIRS = [("Text on page", "text", "page", 4.5), ("Text on surface", "text", "surface", 4.5), ("Text on raised surface", "text", "raised", 4.5),
         ("Muted text on page", "mute", "page", 4.5), ("Muted text on surface", "mute", "surface", 4.5), ("Muted text on raised surface", "mute", "raised", 4.5),
         ("Accent text on surface", "accent", "surface", 4.5), ("Accent text on page", "accent", "page", 4.5), ("Text on accent button", "on-accent", "accent", 4.5),
         ("Good on surface", "good", "surface", 4.5), ("Info on surface", "info", "surface", 4.5), ("Warning on surface", "warn", "surface", 4.5), ("Danger on surface", "bad", "surface", 4.5),
         ("Good on page", "good", "page", 4.5), ("Warning on page", "warn", "page", 4.5), ("Danger on page", "bad", "page", 4.5), ("Info on page", "info", "page", 4.5),
         ("Control border on surface", "edge", "surface", 3), ("Control border on page", "edge", "page", 3),
         ("Focus ring on page", "accent", "page", 3), ("Focus ring on raised surface", "accent", "raised", 3),
         ("Text on the centre", "on-sun", "sun", 4.5), ("Accent text on raised surface", "accent", "raised", 4.5)]
rows, bad = [], []
for name, fg, bg, need in PAIRS:
    r = {"pair": name, "need": need, "light": ratio(light[fg], light[bg]), "dark": ratio(dark[fg], dark[bg])}
    rows.append(r)
    if min(r["light"], r["dark"]) < need: bad.append(r)
r = {"pair": "The centre stands out from the page (its fill when dark, its edge when light)", "need": 3, "light": ratio(light["on-sun"], light["page"]), "dark": ratio(dark["sun"], dark["page"])}
rows.append(r)
if min(r["light"], r["dark"]) < 3: bad.append(r)
cats = json.load(open(os.path.join(ROOT, "data", "categories.json"), encoding="utf-8"))
for c, sh in zip(cats, category_shades(cats)):
    r = {"pair": "Category colour on page and surface: " + c["name"], "need": 3,
         "light": min(ratio(sh["lt"], light["page"]), ratio(sh["lt"], light["surface"])), "dark": min(ratio(sh["dk"], dark["page"]), ratio(sh["dk"], dark["surface"]))}
    rows.append(r)
    if min(r["light"], r["dark"]) < 3: bad.append(r)
json.dump({"contrast": rows, "tokens": {"light": light, "dark": dark}}, open(os.path.join(ROOT, "data", "quality.json"), "w"), indent=1)
for r in rows: print("%-30s need %-3s light %-5s dark %-5s %s" % (r["pair"], r["need"], r["light"], r["dark"], "" if r not in bad else "FAIL"))
sys.exit(1 if bad else 0)
