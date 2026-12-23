#!/usr/bin/env python3
"""Measure the contrast of every colour pair the page uses, straight from site/src/styles.css.
Writes data/quality.json and exits 1 if any pair is below what it needs
(4.5 for text, 3 for control borders and the focus ring: WCAG 2.2). Usage: python3 pipeline/contrast.py"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = open(os.path.join(ROOT, "site", "src", "styles.css"), encoding="utf-8").read()
def tokens(block):
    return dict(re.findall(r"--([a-z-]+):(#[0-9a-fA-F]{6})", block))
light = tokens(re.search(r":root\{(.*?)\}", css, re.S).group(1))
dark = dict(light, **tokens(re.search(r":root\[data-theme=dark\]\{(.*?)\}", css, re.S).group(1)))
def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)
PAIRS = [("Text on page", "text", "page", 4.5), ("Text on surface", "text", "surface", 4.5), ("Text on raised surface", "text", "raised", 4.5),
         ("Muted text on page", "mute", "page", 4.5), ("Muted text on surface", "mute", "surface", 4.5), ("Muted text on raised surface", "mute", "raised", 4.5),
         ("Accent text on surface", "accent", "surface", 4.5), ("Accent text on page", "accent", "page", 4.5), ("Text on accent button", "on-accent", "accent", 4.5),
         ("Good on surface", "good", "surface", 4.5), ("Info on surface", "info", "surface", 4.5), ("Warning on surface", "warn", "surface", 4.5), ("Danger on surface", "bad", "surface", 4.5),
         ("Good on page", "good", "page", 4.5), ("Warning on page", "warn", "page", 4.5), ("Danger on page", "bad", "page", 4.5), ("Info on page", "info", "page", 4.5),
         ("Control border on surface", "edge", "surface", 3), ("Control border on page", "edge", "page", 3),
         ("Focus ring on page", "accent", "page", 3), ("Focus ring on raised surface", "accent", "raised", 3)]
rows, bad = [], []
for name, fg, bg, need in PAIRS:
    r = {"pair": name, "need": need, "light": ratio(light[fg], light[bg]), "dark": ratio(dark[fg], dark[bg])}
    rows.append(r)
    if min(r["light"], r["dark"]) < need: bad.append(r)
json.dump({"contrast": rows, "tokens": {"light": light, "dark": dark}}, open(os.path.join(ROOT, "data", "quality.json"), "w"), indent=1)
for r in rows: print("%-30s need %-3s light %-5s dark %-5s %s" % (r["pair"], r["need"], r["light"], r["dark"], "" if r not in bad else "FAIL"))
sys.exit(1 if bad else 0)
