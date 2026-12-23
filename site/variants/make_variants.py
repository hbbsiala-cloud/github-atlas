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
# each category sits beside its main job: the table is "main" in data/jobs.json, written by hand for the owner to check
group = {j["name"]: list(j["main"]) for j in jobs}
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
    return "#ffffff" if 1.05 / (lum + 0.05) >= (lum + 0.05) / 0.0649 else "#14203a"
def readable(col):
    r, g, b = (int(col[i:i+2], 16) / 255 for i in (1, 3, 5))
    lin = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    lum = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return max(1.05 / (lum + 0.05), (lum + 0.05) / 0.0649) >= 4.5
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
        width = math.radians(a1 - a0) * 234; longest = max(len(w) for w in j.split()) * 12.5 * 0.62
        if longest > width - 8:  # a narrow wedge: the name runs along it, centred, sized to its depth
            size = min(12, 124 / (len(j) * 0.6)); x, y = pt(CX, CY, 234, jobang[j]); rot = jobang[j] - 90 if jobang[j] <= 180 else jobang[j] + 90
            s.append(f'<text x="{x:.1f}" y="{y:.1f}" dy=".35em" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" font-size="{size:.1f}" font-weight="600" fill="#ffffff" text-anchor="middle">{esc(j)}</text>')
        else:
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
    rj = {}  # a pill is 124 by 46: push pills apart along their spoke until no two overlap
    for n, (j, a) in enumerate(jobpos.items()):
        r = 205
        while any(abs(pt(CX, CY, r, a)[0] - pt(CX, CY, r2, jobpos[k])[0]) < 132 and abs(pt(CX, CY, r, a)[1] - pt(CX, CY, r2, jobpos[k])[1]) < 54 for k, r2 in rj.items()): r += 6
        rj[j] = r
    assert max(rj.values()) <= 325, rj  # the largest bubble starts at 367
    for c, j in order:
        if j:
            xa, ya = pt(CX, CY, rj[j] + 23, jobpos[j]); xb, yb = pt(CX, CY, 400, ang[c]); xm, ym = pt(CX, CY, (rj[j] + 423) / 2, (jobpos[j] + ang[c]) / 2)
            s.append(f'<path d="M{xa:.1f},{ya:.1f}Q{xm:.1f},{ym:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{cats[c]["color"]}" stroke-width="1.6" opacity=".55"/>')
    for c, _ in order:
        x, y = pt(CX, CY, 400, ang[c]); r = 12 + 3.1 * math.sqrt(count[c])
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{cats[c]["color"]}"/>' + (f'<text x="{x:.1f}" y="{y+4:.1f}" font-size="11.5" font-weight="700" fill="{on(cats[c]["color"])}" text-anchor="middle">{count[c]}</text>' if readable(cats[c]["color"]) else ""))
        s.append(radial(CX, CY, 400 + r + 9, ang[c], f'{cats[c]["name"]}  {count[c]}', ink))
    for j, a in jobpos.items():
        x, y = pt(CX, CY, rj[j], a); s.append(f'<rect x="{x-62:.1f}" y="{y-23:.1f}" width="124" height="46" rx="23" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/>' + lines(x, y, j, ink, 12, 600, 13))
    for c, _ in order:
        s.append(f'<path d="{arc(CX, CY, 96, 110, ang[c] - STEP/2, ang[c] + STEP/2)}" fill="{cats[c]["color"]}"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="96" fill="#ffffff"/><text x="{CX}" y="{CY-14}" font-size="22" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[0]}</text><text x="{CX}" y="{CY+13}" font-size="22" font-weight="700" fill="{ink}" text-anchor="middle">{NAME[1]}</text><text x="{CX}" y="{CY+38}" font-size="12.5" fill="#4a5674" text-anchor="middle">{SUB}</text>')
    return "".join(s) + "</svg>"
def phone(kind):
    w, h = 400, 860
    pal = {"a": ("#0e1838", "#e6ebfb", "#1a2857", "#9db1ff", "#f5c542", "#14203a"), "b": ("#ffffff", "#14203a", "#ffffff", "#1b2a55", "#ffffff", "#14203a"), "c": ("#edf2fb", "#14203a", "#ffffff", "#14203a", "#ffffff", "#14203a")}[kind]
    bg, ink, pill, pillline, sun, sunink = pal
    s = [head(w, h, bg, f"Look {kind.upper()} on a phone", "The centre on top, jobs in a row, and the categories of the picked job under it.", kind + "p")]
    field = "#1a2857" if kind == "a" else "#ffffff"
    s.append(f'<rect x="20" y="16" width="278" height="40" rx="20" fill="{field}" stroke="{ink}" stroke-opacity=".35"/><circle cx="42" cy="35" r="6" fill="none" stroke="{ink}" stroke-width="1.6" opacity=".7"/><line x1="46.5" y1="39.5" x2="51" y2="44" stroke="{ink}" stroke-width="1.6" opacity=".7"/><text x="60" y="41" font-size="14" fill="{ink}" opacity=".7">Search 575 repositories</text>')
    s.append(f'<rect x="308" y="16" width="72" height="40" rx="20" fill="none" stroke="{ink}" stroke-opacity=".5" stroke-width="1.5"/><text x="344" y="41" font-size="14" font-weight="600" fill="{ink}" text-anchor="middle">List</text><g transform="translate(0,50)">')
    cx, cy = 200, 150
    for c, _ in order: s.append(f'<path d="{arc(cx, cy, 88, 104 + 1.6*math.sqrt(count[c]), ang[c] - STEP/2 + .5, ang[c] + STEP/2 - .5)}" fill="{cats[c]["color"]}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="{sun}"' + (f' stroke="{ink}" stroke-width="1.5"' if kind != "a" else "") + "/>")
    s.append(f'<text x="{cx}" y="{cy-10}" font-size="19" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[0]}</text><text x="{cx}" y="{cy+13}" font-size="19" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[1]}</text><text x="{cx}" y="{cy+34}" font-size="11.5" fill="{sunink}" opacity=".75" text-anchor="middle">{SUB}</text>')
    s.append(f'<text x="20" y="302" font-size="13" font-weight="600" fill="{ink}" opacity=".75">Your job</text>')
    x = 20; picked = "Marketer"
    for j in list(jobcats)[:4]:
        wd = 26 + 7.6 * len(j); picked_now = j == picked
        s.append(f'<rect x="{x}" y="316" width="{wd:.0f}" height="40" rx="20" fill="{pillline if picked_now else pill}" stroke="{pillline}" stroke-width="1.5"/><text x="{x+wd/2:.0f}" y="341" font-size="14" font-weight="600" fill="{("#0e1838" if kind=="a" else "#ffffff") if picked_now else ink}" text-anchor="middle">{esc(j)}</text>')
        x += wd + 8
    s.append(f'<text x="20" y="398" font-size="13" font-weight="600" fill="{ink}" opacity=".75">Categories for a marketer</text>')
    y = 414
    for c in sorted(group[picked] + [c for c in jobcats[picked] if c not in group[picked]], key=lambda c: (c not in group[picked], -count[c]))[:6]:
        rowbg, rowink = ("#1a2857", "#e6ebfb") if kind == "a" else ("#ffffff", "#14203a")
        s.append(f'<rect x="20" y="{y}" width="360" height="46" rx="12" fill="{rowbg}" stroke="{ink}" stroke-opacity=".18"/><rect x="20" y="{y}" width="12" height="46" rx="6" fill="{cats[c]["color"]}"/><circle cx="52" cy="{y+23}" r="9" fill="{cats[c]["color"]}"/><text x="72" y="{y+28}" font-size="15" font-weight="600" fill="{rowink}">{esc(cats[c]["name"])}</text><text x="364" y="{y+28}" font-size="14" fill="{rowink}" text-anchor="end">{count[c]}</text>')
        y += 54
    s.append(f'<rect x="20" y="{y+8}" width="360" height="46" rx="12" fill="none" stroke="{ink}" stroke-opacity=".5" stroke-width="1.5"/><text x="200" y="{y+36}" font-size="15" font-weight="600" fill="{ink}" text-anchor="middle">All 34 categories</text>')
    s.append(f'</g><rect x="372" y="360" width="28" height="52" fill="{bg}" opacity=".75"/>')
    return "".join(s) + "</svg>"
def laptop(kind):
    w, h = 1280, 720
    bg, ink, disc, edge, sun, sunink = {"a": ("#0e1838", "#e6ebfb", "#1a2857", "#9db1ff", "#f5c542", "#14203a"), "b": ("#ffffff", "#14203a", "#1b2a55", "#1b2a55", "#ffffff", "#14203a"), "c": ("#edf2fb", "#14203a", "#ffffff", "#14203a", "#ffffff", "#14203a")}[kind]
    s = [head(w, h, bg, f"Look {kind.upper()} on a laptop", "The whole ring on one screen, with every job and category named in the list beside it.", kind + "l")]
    cx, cy, R, RJ = 370, 372, 292, 170
    names = list(group)
    if kind == "b":
        for c, _ in order: s.append(f'<path d="{arc(cx, cy, R - 16 - 4.6*math.sqrt(count[c]), R, ang[c]-STEP/2+.45, ang[c]+STEP/2-.45)}" fill="{cats[c]["color"]}"/>')
        for i, (j, (a0, a1)) in enumerate(span.items()): s.append(f'<path d="{arc(cx, cy, 120, 216, a0+.6, a1-.6)}" fill="{"#1b2a55" if i % 2 == 0 else "#2a3d7a"}"/>')
    else:
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{"#2b3c73" if kind=="a" else "#c9d5ee"}" stroke-width="1.2"/>')
        if kind == "c":
            for c, j in order:
                if j:
                    xa, ya = pt(cx, cy, RJ + 20, jobpos[j]); xb, yb = pt(cx, cy, R, ang[c]); xm, ym = pt(cx, cy, 236, (jobpos[j] + ang[c]) / 2)
                    s.append(f'<path d="M{xa:.1f},{ya:.1f}Q{xm:.1f},{ym:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{cats[c]["color"]}" stroke-width="1.5" opacity=".55"/>')
        for c, _ in order:
            x, y = pt(cx, cy, R, ang[c]); r = (8 + 1.5*math.sqrt(count[c])) if kind == "a" else (9 + 2.2*math.sqrt(count[c]))
            s.append((f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+6:.1f}" fill="{cats[c]["color"]}" opacity=".28"/>' if kind == "a" else "") + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{cats[c]["color"]}"' + (' stroke="#ffffff" stroke-opacity=".55"' if kind == "a" else "") + "/>")
    for n, j in enumerate(names, 1):
        x, y = pt(cx, cy, RJ, jobpos[j] if kind != "b" else jobang[j])
        if kind != "b": s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{disc}" stroke="{edge}" stroke-width="1.5"/>')
        s.append(f'<text x="{x:.1f}" y="{y+5:.1f}" font-size="14" font-weight="700" fill="{"#ffffff" if kind != "c" else ink}" text-anchor="middle">{n}</text>')
    if kind == "c":
        for c, _ in order: s.append(f'<path d="{arc(cx, cy, 84, 95, ang[c]-STEP/2, ang[c]+STEP/2)}" fill="{cats[c]["color"]}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{84 if kind != "b" else 104}" fill="{sun}"' + (f' stroke="{ink}" stroke-width="1.5"' if kind == "b" else "") + "/>")
    s.append(f'<text x="{cx}" y="{cy-10}" font-size="20" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[0]}</text><text x="{cx}" y="{cy+14}" font-size="20" font-weight="700" fill="{sunink}" text-anchor="middle">{NAME[1]}</text><text x="{cx}" y="{cy+36}" font-size="12" fill="{sunink}" opacity=".75" text-anchor="middle">{SUB}</text>')
    rows = []
    for n, j in enumerate(names, 1):
        rows.append(("job", f"{n}  {j}", None))
        rows += [("cat", cats[c]["name"], c) for c in group[j]]
    rows.append(("job", "No job yet", None)); rows += [("cat", cats[c]["name"], c) for c in loose]
    half = (len(rows) + 1) // 2; colx = (760, 1020)
    if rows[half][0] == "cat" and rows[half - 1][0] == "job": half -= 1
    for i, (kindrow, text, c) in enumerate(rows):
        x = colx[0] if i < half else colx[1]; y = 62 + (i if i < half else i - half) * 27.5
        if kindrow == "job": s.append(f'<text x="{x}" y="{y}" font-size="13" font-weight="700" fill="{ink}">{esc(text)}</text>')
        else: s.append(f'<circle cx="{x+8}" cy="{y-4.5}" r="6.5" fill="{cats[c]["color"]}"/><text x="{x+24}" y="{y}" font-size="13" fill="{ink}">{esc(text)}</text><text x="{x+236}" y="{y}" font-size="12.5" fill="{ink}" opacity=".7" text-anchor="end">{count[c]}</text>')
    return "".join(s) + "</svg>"
out = os.path.join(ROOT, "docs", "design", "variants")
for name, svg, width in (("a-night-wide", wide_night(), 1240), ("b-wheel-wide", wide_wheel(), 1240), ("c-bubbles-wide", wide_bubbles(), 1240), ("a-night-laptop", laptop("a"), 1280), ("b-wheel-laptop", laptop("b"), 1280), ("c-bubbles-laptop", laptop("c"), 1280), ("a-night-phone", phone("a"), 400), ("b-wheel-phone", phone("b"), 400), ("c-bubbles-phone", phone("c"), 400)):
    p = os.path.join(out, name + ".svg"); open(p, "w", encoding="utf-8").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(width if width != 400 else 800), p, "-o", p[:-4] + ".png"], check=True)
print("rows fit:", 62 + 27.5 * ((len(group) + N + 2) // 2) < 720, "| loose", len(loose), "min job gap deg", round(min((a - b) % 360 for a in jobpos.values() for b in jobpos.values() if a != b), 1))
print("slot px on outer ring:", round(2 * math.pi * 400 / N, 1))
subprocess.run(["convert", os.path.join(out, "a-night-phone.png"), os.path.join(out, "b-wheel-phone.png"), os.path.join(out, "c-bubbles-phone.png"), "+append", "-resize", "1500x", os.path.join(out, "phones-side-by-side.png")], check=True)
subprocess.run(["convert", os.path.join(out, "a-night-laptop.png"), os.path.join(out, "b-wheel-laptop.png"), os.path.join(out, "c-bubbles-laptop.png"), "-append", "-resize", "1280x", os.path.join(out, "laptops-stacked.png")], check=True)
