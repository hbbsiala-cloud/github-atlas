"""Colour arithmetic shared by the build and the contrast check. No network, no AI."""
import colorsys, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def themes():
    """The colour tokens of both themes, read from site/src/styles.css. Dark is the base; light overrides it."""
    css = open(os.path.join(ROOT, "site", "src", "styles.css"), encoding="utf-8").read()
    tok = lambda block: dict(re.findall(r"--([a-z-]+):(#[0-9a-fA-F]{6})", block))
    dark = tok(re.search(r":root\{(.*?)\}", css, re.S).group(1))
    light = dict(dark, **tok(re.search(r":root\[data-theme=light\]\{(.*?)\}", css, re.S).group(1)))
    return {"dark": dark, "light": light}

def shade(colour, backgrounds, darker, need=3.1):
    """Keep the hue, move the lightness one small step at a time until the colour stands out from every background."""
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    for _ in range(80):
        out = "#%02x%02x%02x" % tuple(round(x * 255) for x in colorsys.hls_to_rgb(h, l, s))
        if min(ratio(out, bg) for bg in backgrounds) >= need: return out
        l = max(0, l - .012) if darker else min(1, l + .012)
    return out

def category_shades(cats):
    """For each category: its colour as shown on the dark page and on the light page."""
    t = themes()
    return [{"dk": shade(c["color"], (t["dark"]["page"], t["dark"]["surface"]), False),
             "lt": shade(c["color"], (t["light"]["page"], t["light"]["surface"]), True)} for c in cats]
