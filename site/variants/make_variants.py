#!/usr/bin/env python3
"""Draws three candidate looks of the first screen as still pictures (wide and phone), from the real data.
No network. Needs rsvg-convert for the PNG files. Usage: python3 site/variants/make_variants.py"""
import json, math, os, subprocess, html
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json"), encoding="utf-8"))
cats, jobs, projects = L("categories"), L("jobs"), L("projects")
count = {c["id"]: sum(1 for p in projects if p["cat"] == c["id"]) for c in cats}
byname = {c["name"]: c["id"] for c in cats}
jobcats = {j["name"]: list(j["cats"]) for j in jobs}
# design decision: three categories that had no job get one
for cat, js in (("Lists and collections", ("Developer", "Everyday user")), ("Finance", ("Founder", "Data analyst")), ("Hardware and robotics", ("Scientist or researcher", "Developer"))):
    for j in js:
        if byname[cat] not in jobcats[j]: jobcats[j].append(byname[cat])
# each category sits next to one job: spread them evenly so no job is crowded
group = {j: [] for j in jobcats}
for c in sorted(cats, key=lambda c: sum(c["id"] in v for v in jobcats.values())):
    cand = [j for j, v in jobcats.items() if c["id"] in v]
    if cand: group[min(cand, key=lambda j: len(group[j]))].append(c["id"])
loose = [c["id"] for c in cats if not any(c["id"] in v for v in group.values())]
order = []  # (category id, job name or None)
for j in jobcats:
    order += [(c, j) for c in sorted(group[j], key=lambda c: -count[c])]
order += [(c, None) for c in loose]
N = len(order); STEP = 360.0 / N
ang = {c: (i + 0.5) * STEP for i, (c, _) in enumerate(order)}
jobang = {j: sum(ang[c] for c in group[j]) / len(group[j]) for j in group if group[j]}
span = {j: (min(ang[c] for c in group[j]) - STEP / 2, max(ang[c] for c in group[j]) + STEP / 2) for j in jobang}
def spread(pos, gap):
    """Push job positions apart on the circle until neighbours are at least `gap` degrees apart."""
    pos = dict(pos); names = sorted(pos, key=pos.get)
    for _ in range(400):
        moved = False
        for i, n in enumerate(names):
            m = names[(i + 1) % len(names)]; d = (pos[m] - pos[n]) % 360
            if d < gap - 0.01:
                pos[n] -= (gap - d) / 2; pos[m] += (gap - d) / 2; moved = True
        if not moved: break
    return pos
jobpos = spread(jobang, 26.5)
esc = html.escape
def on(col):
    """Text colour that stays readable on a category colour: white or ink, whichever contrasts more."""
    r, g, b = (int(col[i:i+2], 16) / 255 for i in (1, 3, 5))
    lin = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    lum = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return "#ffffff" if 1.05 / (lum + 0.05) >= (lum + 0.05) / 0.0189 else "#14203a"
def pt(cx, cy, r, a):
    t = math.radians(a - 90); return cx + r * math.cos(t), cy + r * math.sin(t)
def arc(cx, cy, r0, r1, a0, a1):
    x0, y0 = pt(cx, cy, r1, a0); x1, y1 = pt(cx, cy, r1, a1); x2, y2 = pt(cx, cy, r0, a1); x3, y3 = pt(cx, cy, r0, a0)
    big = 1 if a1 - a0 > 180 else 0
    return f"M{x0:.1f},{y0:.1f}A{r1},{r1} 0 {big} 1 {x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}A{r0},{r0} 0 {big} 0 {x3:.1f},{y3:.1f}Z"
def radial(cx, cy, r, a, text, fill, size=13, weight=400):
    x, y = pt(cx, cy, r, a)
    if a <= 180: return f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({a-90:.1f} {x:.1f} {y:.1f})" font-size="{size}" font-weight="{weight}" fill="{fill}" dominant-baseline="middle">{esc(text)}</text>'
    return f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({a+90:.1f} {x:.1f} {y:.1f})" font-size="{size}" font-weight="{weight}" fill="{fill}" dominant-baseline="middle" text-anchor="end">{esc(text)}</text>'
def lines(x, y, text, fill, size=12, weight=600, maxc=12):
    words, out, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > maxc: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    out.append(cur); lh = size * 1.18; y0 = y - lh * (len(out) - 1) / 2
    return "".join(f'<text x="{x:.1f}" y="{y0 + i*lh + size*0.35:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="middle">{esc(t)}</text>' for i, t in enumerate(out))
FONT = "IBM Plex Sans, DejaVu Sans, Liberation Sans, sans-serif"
def head(w, h, bg, title, desc, slug):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="{slug}-title {slug}-desc" font-family="{FONT}">'
            f'<title id="{slug}-title">{esc(title)}</title><desc id="{slug}-desc">{esc(desc)}</desc><rect width="{w}" height="{h}" fill="{bg}"/>')
NAME = ("Center of", "Gravity"); SUB = f"{len(projects)} repositories"
DESC = "The Atlas in the centre, eleven jobs on the inner ring and thirty-four categories on the outer ring, each category next to the job it serves most."
W = 1240; CX = CY = W / 2
def wide_night():
    ink, bg = "#e6ebfb", "#0e1838"
    s = [head(W, W, bg, "Look A: night orrery", DESC, "a")]
    import random; rnd = random.Random(7)
    s += [f'<circle cx="{rnd.uniform(0,W):.0f}" cy="{rnd.uniform(0,W):.0f}" r="{rnd.choice([.8,1,1.3])}" fill="#9fb0e6" opacity=".45"/>' for _ in range(70)]
    s += [f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="#2b3c73" stroke-width="1"/>' for r in (225, 400)]
    for j, (a0, a1) in span.items():
        x0, y0 = pt(CX, CY, 312, a0 + 1.2); x1, y1 = pt(CX, CY, 312, a1 - 1.2)
        s.append(f'<path d="M{x0:.1f},{y0:.1f}A312,312 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="#5068b8" stroke-width="2" stroke-linecap="round"/>')
        xa, ya = pt(CX, CY, 270, jobpos[j]); xb, yb = pt(CX, CY, 312, jobang[j]); s.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="#5068b8" stroke-width="2"/>')
    for c, _ in order:
        col = cats[c]["color"]; x, y = pt(CX, CY, 400, ang[c]); r = 9 + 1.7 * math.sqrt(count[c])
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+7:.1f}" fill="{col}" opacity=".28"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" stroke="#ffffff" stroke-opacity=".55" stroke-width="1"/>')
        s.append(radial(CX, CY, 432, ang[c], f'{cats[c]["name"]}  {count[c]}', ink))
    for j, a in jobpos.items():
        x, y = pt(CX, CY, 225, a); s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="45" fill="#1a2857" stroke="#9db1ff" stroke-width="1.5"/>' + lines(x, y, j, "#ffffff", 12))
    s.append(f'<circle cx="{CX}" cy="{CY}" r="108" fill="none" stroke="#f5c542" stroke-opacity=".45" stroke-width="1.5"/><circle cx="{CX}" cy="{CY}" r="124" fill="none" stroke="#f5c542" stroke-opacity=".2" stroke-width="1"/><circle cx="{CX}" cy="{CY}" r="92" fill="#f5c542"/>')
    s.append(f'<text x="{CX}" y="{CY-16}" font-size="23" font-weight="700" fill="#14203a" text-anchor="middle">{NAME[0]}</text><text x="{CX}" y="{CY+12}" font-size="23" font-weight="700" fill="#14203a" text-anchor="middle">{NAME[1]}</text><text x="{CX}" y="{CY+38}" font-size="12.5" fill="#3b3410" text-anchor="middle">{SUB}</text>')
    return "".join(s) + "</svg>"
def wide_wheel():
    ink = "#14203a"; s = [head(W, W, "#ffffff", "Look B: daylight colour wheel", DESC, "b")]
    for c, _ in order:
        depth = 22 + 6.5 * math.sqrt(count[c]); a = ang[c]
        s.append(f'<path d="{arc(CX, CY, 400 - depth, 400, a - STEP/2 + .45, a + STEP/2 - .45)}" fill="{cats[c]["color"]}"/>')
        s.append(radial(CX, CY, 412, a, f'{cats[c]["name"]}  {count[c]}', ink))
    for i, (j, (a0, a1)) in enumerate(span.items()):
        s.append(f'<path d="{arc(CX, CY, 168, 300, a0 + .6, a1 - .6)}" fill="{"#1b2a55" if i % 2 == 0 else "#2a3d7a"}"/>')
        x, y = pt(CX, CY, 234, jobang[j]); s.append(lines(x, y, j, "#ffffff", 12.5, 600, 11))
    if loose:
        a0 = min(ang[c] for c in loose) - STEP/2; a1 = max(ang[c] for c in loose) + STEP/2
        s.append(f'<path d="{arc(CX, CY, 168, 300, a0 + .6, a1 - .6)}" fill="#e7ebf5"/>'); x, y = pt(CX, CY, 234, (a0 + a1) / 2); s.append(lines(x, y, "No job yet", ink, 11, 500, 6))
    s.append(f'<circle cx="{CX}" cy="{CY}" r="150" fill="#ffffff"/><circle cx="{CX}" cy="{CY}" r="128" fill="none" stroke="{ink}" stroke-width="2"/>')
    s.append(f'<text x="{CX}" y="{CY-16}" font-size="27" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[0]}</text><text x="{CX}" y="{CY+16}" font-size="27" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[1]}</text><text x="{CX}" y="{CY+44}" font-size="13" fill="#4a5674" text-anchor="middle">{SUB}</text>')
    return "".join(s) + "</svg>"
def wide_bubbles():
    ink, bg = "#14203a", "#edf2fb"; s = [head(W, W, bg, "Look C: bubbles and threads", DESC, "c")]
    s.append(f'<circle cx="{CX}" cy="{CY}" r="400" fill="none" stroke="#c9d5ee" stroke-width="1.5" stroke-dasharray="2 7"/>')
    for c, j in order:
        if j:
            xa, ya = pt(CX, CY, 248, jobpos[j]); xb, yb = pt(CX, CY, 400, ang[c]); xm, ym = pt(CX, CY, 320, (jobpos[j] + ang[c]) / 2)
            s.append(f'<path d="M{xa:.1f},{ya:.1f}Q{xm:.1f},{ym:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{cats[c]["color"]}" stroke-width="1.6" opacity=".55"/>')
    for c, _ in order:
        x, y = pt(CX, CY, 400, ang[c]); r = 12 + 3.1 * math.sqrt(count[c])
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{cats[c]["color"]}"/><text x="{x:.1f}" y="{y+4:.1f}" font-size="11.5" font-weight="700" fill="{on(cats[c]["color"])}" text-anchor="middle">{count[c]}</text>')
        s.append(radial(CX, CY, 400 + r + 9, ang[c], cats[c]["name"], ink))
    for j, a in jobpos.items():
        x, y = pt(CX, CY, 225, a); s.append(f'<rect x="{x-62:.1f}" y="{y-23:.1f}" width="124" height="46" rx="23" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/>' + lines(x, y, j, ink, 12, 600, 13))
    for c, _ in order:
        s.append(f'<path d="{arc(CX, CY, 96, 110, ang[c] - STEP/2, ang[c] + STEP/2)}" fill="{cats[c]["color"]}"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="96" fill="#ffffff"/><text x="{CX}" y="{CY-14}" font-size="22" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[0]}</text><text x="{CX}" y="{CY+13}" font-size="22" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[1]}</text><text x="{CX}" y="{CY+38}" font-size="12.5" fill="#4a5674" text-anchor="middle">{SUB}</text>')
    return "".join(s) + "</svg>"
def phone(kind):
    w, h = 400, 860
    pal = {"a": ("#0e1838", "#e6ebfb", "#1a2857", "#9db1ff", "#f5c542", "#14203a"), "b": ("#ffffff", "#14203a", "#1b2a55", "#1b2a55", "#ffffff", "#14203a"), "c": ("#edf2fb", "#14203a", "#ffffff", "#14203a", "#ffffff", "#14203a")}[kind]
    bg, ink, pill, pillline, sun, sunink = pal
    s = [head(w, h, bg, f"Look {kind.upper()} on a phone", "The centre on top, jobs in a row, and the categories of the picked job under it.", kind + "p")]
    cx, cy = 200, 150
    for c, _ in order: s.append(f'<path d="{arc(cx, cy, 88, 104 + 1.6*math.sqrt(count[c]), ang[c] - STEP/2 + .5, ang[c] + STEP/2 - .5)}" fill="{cats[c]["color"]}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="{sun}"' + (f' stroke="{ink}" stroke-width="1.5"' if kind != "a" else "") + "/>")
    s.append(f'<text x="{cx}" y="{cy-10}" font-size="19" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[0]}</text><text x="{cx}" y="{cy+13}" font-size="19" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[1]}</text><text x="{cx}" y="{cy+34}" font-size="11.5" fill="{sunink}" opacity=".75" text-anchor="middle">{SUB}</text>')
    s.append(f'<text x="20" y="302" font-size="13" font-weight="600" fill="{ink}" opacity=".75">Your job</text>')
    x = 20; picked = "Marketer"
    for j in list(jobcats)[:4]:
        wd = 26 + 7.6 * len(j); picked_now = j == picked
        s.append(f'<rect x="{x}" y="316" width="{wd:.0f}" height="40" rx="20" fill="{pillline if picked_now else pill}" stroke="{pillline}" stroke-width="1.5"/><text x="{x+wd/2:.0f}" y="341" font-size="14" font-weight="600" fill="{("#0e1838" if kind=="a" else "#ffffff") if picked_now else (ink if kind!="b" else "#ffffff")}" text-anchor="middle">{esc(j)}</text>')
        x += wd + 8
    s.append(f'<text x="20" y="398" font-size="13" font-weight="600" fill="{ink}" opacity=".75">Categories for a marketer</text>')
    y = 414
    for c in sorted(jobcats[picked], key=lambda c: -count[c]):
        s.append(f'<rect x="20" y="{y}" width="360" height="46" rx="12" fill="{cats[c]["color"]}"/><text x="36" y="{y+28}" font-size="15" font-weight="600" fill="{on(cats[c]["color"])}">{esc(cats[c]["name"])}</text><text x="364" y="{y+28}" font-size="14" fill="{on(cats[c]["color"])}" text-anchor="end">{count[c]}</text>')
        y += 54
    s.append(f'<rect x="20" y="{y+8}" width="360" height="46" rx="12" fill="none" stroke="{ink}" stroke-opacity=".5" stroke-width="1.5"/><text x="200" y="{y+36}" font-size="15" font-weight="600" fill="{ink}" text-anchor="middle">All 34 categories</text>')
    return "".join(s) + "</svg>"
out = os.path.join(ROOT, "docs", "design", "variants")
for name, svg, width in (("a-night-wide", wide_night(), 1240), ("b-wheel-wide", wide_wheel(), 1240), ("c-bubbles-wide", wide_bubbles(), 1240), ("a-night-phone", phone("a"), 400), ("b-wheel-phone", phone("b"), 400), ("c-bubbles-phone", phone("c"), 400)):
    p = os.path.join(out, name + ".svg"); open(p, "w", encoding="utf-8").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(width if width == 1240 else 800), p, "-o", p[:-4] + ".png"], check=True)
print({j: len(v) for j, v in group.items()}, "loose", len(loose), "min job gap deg", round(min((a - b) % 360 for a in jobpos.values() for b in jobpos.values() if a != b), 1))
print("slot px on outer ring:", round(2 * math.pi * 400 / N, 1))
