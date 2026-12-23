/* ---------- the map: one sky you travel through ----------
   Home shows the jobs. A job shows its categories. A category shows its repositories. A repository shows its record.
   Every place is a plain link (#j-..., #c-..., #p-...), so Back, bookmarks and screen readers work without the drawing.
   The list in the panel is the real content; the sky is a picture of the same items for people who use a pointer.
   Rules followed: docs/research/rules (diagram-design, emilkowalski/skills, agent-skills, security-audit-skill). */
const sl = slugOf;
const jobBy = new Map(jobs.map(j => [sl(j.name), j])), catBy = new Map(cats.map(c => [sl(c.name), c]));
const mainJob = c => jobs.find(j => j.main.includes(c.id));
const inCat = c => projects.filter(p => p.cat == c.id);
const catCount = new Map(cats.map(c => [c.id, inCat(c).length]));
const jobCount = j => j.main.reduce((n, id) => n + catCount.get(id), 0);   // a job counts its own main categories, so the jobs add up without counting anything twice
const praised = p => vLevel(p) == 1 ? 0 : vLevel(p) == 2 ? 1 : 2;   // TOP, then PROMISING; a warning or "too early" earns no lift
const best = (a, b) => praised(a) - praised(b) || starsOf(b) - starsOf(a);
const starSize = p => (2 + Math.max(0, Math.log10(Math.max(100, starsOf(p))) - 2) * 1.1).toFixed(2);   // 1 thousand stars and 250 thousand stars look clearly different
const short = (p, set) => set.filter(o => o.name == p.name).length > 1 ? p.repo : p.name;   // two repositories can share a name
const FAMILIES = [...new Set(jobs.map(j => j.family))];
const DEPTH = { home: 0, job: 1, cat: 2, repo: 3 };
const tint = c => `--c:var(--k${c.id})`;                 // the category's colour in the current theme (written by the build)
const many = (n, one, more) => n + " " + (n == 1 ? one : more || one + "s");
const still = matchMedia("(prefers-reduced-motion: reduce)");
let here = null, lastPointer = -1e9, catFilter = { say: false, sec: false, fresh: false }, filterCat = -1, lit = "", coreRest = "";

function spacePlace(h) {                                  // the hash is outside input: it is only ever looked up, never written into the page
  if (h == "" || h == "space") return { kind: "home" };
  if (h == "by-category") return { kind: "home", by: "cat" };
  const k = h.slice(0, 2), v = h.slice(2);
  if (k == "j-" && jobBy.has(v)) return { kind: "job", job: jobBy.get(v) };
  if (k == "c-" && catBy.has(v)) return { kind: "cat", cat: catBy.get(v) };
  if (k == "p-" && bySlug.has(v)) return { kind: "repo", p: bySlug.get(v) };
  return null;
}
const hrefOf = pl => pl.kind == "job" ? "#j-" + sl(pl.job.name) : pl.kind == "cat" ? "#c-" + sl(pl.cat.name) : pl.kind == "repo" ? "#p-" + pl.p.slug : pl.by ? "#by-category" : "#space";
function parentOf(pl) {
  if (pl.kind == "repo") return { kind: "cat", cat: cats[pl.p.cat] };
  if (pl.kind == "cat") { const j = mainJob(pl.cat); return j ? { kind: "job", job: j } : { kind: "home", by: "cat" }; }
  return { kind: "home" };
}
function spaceUp() { if (here && here.kind != "home") location.hash = hrefOf(parentOf(here)); }

/* ---- geometry: positions are percentages of the sky; 0 degrees is the top, angles run clockwise ---- */
const at = (deg, r) => { const a = (deg - 90) * Math.PI / 180; return [50 + r * Math.cos(a), 50 + r * Math.sin(a)]; };
const ring = (n, r, start = 0) => Array.from({ length: n }, (_, i) => { const deg = start + i * 360 / n; return { deg, r, xy: at(deg, r) }; });
function node(o, i, dir) {                               // one thing in the sky: a link the pointer can use; keyboards use the list
  const [x, y] = o.xy, a = (o.deg - 90) * Math.PI / 180, d = (o.r > 36 ? 16 : 10) * (dir < 0 ? 1 : -1);
  return `<a class="b ${o.cls}" href="${esc(o.href)}" tabindex="-1" data-k="${esc(o.k)}" data-n="${esc(o.name)}" data-s="${esc(o.sub || "")}" title="${esc(o.title || o.name)}" style="left:${x.toFixed(2)}%;top:${y.toFixed(2)}%;${o.tint || ""};--z:${o.size};--dx:${(d * Math.cos(a)).toFixed(1)}px;--dy:${(d * Math.sin(a)).toFixed(1)}px;animation-delay:${Math.min(i, 3) * 30}ms"><span class="d">${o.icon ? ic(o.icon) : ""}</span>${o.label ? `<span class="l">${o.label}</span>` : ""}</a>`;
}
function homeNodes() {
  const gap = 14, slot = (360 - gap * FAMILIES.length) / jobs.length, out = [], lines = [], fams = [];
  let deg = gap / 2;
  for (const f of FAMILIES) {
    const mine = jobs.filter(j => j.family == f), a0 = deg;
    for (const j of mine) {
      const mid = deg + slot / 2;
      out.push({ k: "j-" + sl(j.name), href: "#j-" + sl(j.name), name: j.name, sub: many(jobCount(j), "repository", "repositories"), cls: "job", size: 9.4, icon: j.icon, label: esc(j.name), deg: mid, r: 33.5, xy: at(mid, 33.5) });
      j.main.forEach((id, n) => {                         // the job's own categories sit on the outer orbit, right beside it
        const c = cats[id], m = mid + (n - (j.main.length - 1) / 2) * Math.min(4.4, (slot - 3) / j.main.length);
        out.push({ k: "c-" + sl(c.name), href: "#c-" + sl(c.name), name: c.name, sub: many(catCount.get(id), "repository", "repositories"), cls: "moon", tint: tint(c), size: (1.6 + Math.sqrt(catCount.get(id)) * .17).toFixed(2), deg: m, r: 46.5, xy: at(m, 46.5) });
      });
      deg += slot;
    }
    const [x1, y1] = at(deg + gap / 2, 25), [x2, y2] = at(deg + gap / 2, 49);
    lines.push(`<line x1="${x1.toFixed(2)}" y1="${y1.toFixed(2)}" x2="${x2.toFixed(2)}" y2="${y2.toFixed(2)}"/>`);
    fams.push({ name: f, xy: at((a0 + deg) / 2, 17.5) });
    deg += gap;
  }
  return { nodes: out, lines, fams };
}

/* ---- the panel: the readable list that holds everything the sky shows, and more ---- */
const trail = pl => {
  const steps = []; for (let x = pl; ; x = parentOf(x)) { steps.unshift(x); if (x.kind == "home") break; }
  const name = x => x.kind == "job" ? x.job.name : x.kind == "cat" ? x.cat.name : x.kind == "repo" ? x.p.repo : "Center of Gravity";
  return steps.length < 2 ? "" : `<nav class="trail" aria-label="Where you are"><ol>${steps.map((x, i) => i < steps.length - 1 ? `<li><a href="${hrefOf(x)}">${esc(name(x))}</a></li>` : `<li aria-current="page">${esc(name(x))}</li>`).join("")}</ol></nav>`;
};
const jobRow = j => `<li><a class="prow" href="#j-${sl(j.name)}" data-k="j-${sl(j.name)}"><span class="pi">${ic(j.icon)}</span><span class="pt"><b>${esc(j.name)}</b><span>${esc(j.about)}</span></span><span class="pc mono">${jobCount(j)}</span></a></li>`;
const catRow = c => `<li><a class="prow" href="#c-${sl(c.name)}" data-k="c-${sl(c.name)}"><span class="pi"><i class="dot big" style="${tint(c)}"></i></span><span class="pt"><b>${esc(c.name)}</b><span>${esc(c.blurb)}</span></span><span class="pc mono">${catCount.get(c.id)}</span></a></li>`;
const repoRow = p => `<li><a class="prow" href="#p-${p.slug}" data-k="p-${p.slug}"><span class="pt"><b class="mono">${esc(p.name)}</b><span>${esc(p.what)}</span><span class="pm">${vTag(p)}${secTag(p)}</span></span><span class="pc mono" title="Stars on GitHub">${fmt(starsOf(p))}</span></a></li>`;
const pgroup = (title, rows) => rows.length ? `<h3>${esc(title)}</h3><ul class="plist">${rows.join("")}</ul>` : "";

function panelHome(pl) {
  const head = `<h2 id="h-space" tabindex="-1">AI on GitHub, in one place</h2>
<p class="lead">${projects.length} repositories. Pick your job to see what matters for you, or look by category.</p>
<p class="seg"><a class="btn" href="#space"${pl.by ? "" : ' aria-current="true"'}>By job</a><a class="btn" href="#by-category"${pl.by ? ' aria-current="true"' : ""}>By category</a><a class="btn" href="#explore">Full list with filters</a></p>`;
  if (!pl.by) return head + FAMILIES.map(f => pgroup(f, jobs.filter(j => j.family == f).map(jobRow))).join("");
  const loose = cats.filter(c => !mainJob(c));
  return head + jobs.map(j => pgroup(j.name, j.main.map(id => catRow(cats[id])))).join("") + pgroup("Not sorted yet", loose.map(catRow));
}
function panelJob(j) {
  const also = j.cats.filter(id => !j.main.includes(id)).sort((a, b) => catCount.get(b) - catCount.get(a));
  const top = projects.filter(p => j.main.includes(p.cat)).sort(best).slice(0, 5);
  return `<h2 id="h-space" tabindex="-1">${esc(j.name)}</h2><p class="lead">${esc(j.about)}</p>` +
    pgroup("Main categories", j.main.map(id => catRow(cats[id]))) + pgroup("Strongest repositories for this job", top.map(repoRow)) + pgroup("Also useful", also.map(id => catRow(cats[id])));
}
function catList(c) {
  const year = String(new Date().getUTCFullYear());
  const rows = inCat(c).filter(p => (!catFilter.say || p.v) && (!catFilter.sec || secState(p).k == "ok") && (!catFilter.fresh || p.created >= year)).sort(best);
  return rows.length ? `<ul class="plist">${rows.map(repoRow).join("")}</ul>` : `<p class="small">${inCat(c).length ? "Nothing here matches these filters. Turn one off to see more." : "This category has no repositories yet."}</p>`;
}
function panelCat(c) {
  const chip = (k, text) => `<button class="btn" data-flt="${k}" aria-pressed="${catFilter[k]}">${text}</button>`;
  return `<h2 id="h-space" tabindex="-1"><i class="dot big" style="${tint(c)}"></i>${esc(c.name)}</h2><p class="lead">${esc(c.blurb)}. ${many(catCount.get(c.id), "repository", "repositories")}: best reviewed first, then by stars on GitHub.</p>
<p class="seg" id="catfilters">${chip("say", "People have reviewed it")}${chip("sec", "Passed the light security check")}${chip("fresh", "Created this year")}</p><div id="catlist">${catList(c)}</div>`;
}

/* ---- drawing a place ---- */
function drawSpace(pl, back) {
  const dir = here ? DEPTH[pl.kind] - DEPTH[here.kind] : 0, first = !here, samePicture = here && here.kind == "home" && pl.kind == "home";
  const moved = !here || hrefOf(here) != hrefOf(pl);
  if (pl.kind == "cat" && pl.cat.id != filterCat) { catFilter = { say: false, sec: false, fresh: false }; filterCat = pl.cat.id; }   // filters last until another category is opened
  here = pl; lit = "";
  let nodes = [], extra = "", core = "", label = "", say = "", upTo = "#space";
  if (pl.kind == "home") {
    const h = homeNodes(); nodes = h.nodes;
    extra = `<circle cx="50" cy="50" r="33.5"/><circle cx="50" cy="50" r="46.5"/>${h.lines.join("")}`;
    core = `<b>Center of Gravity</b><span>${many(projects.length, "repository", "repositories")}</span>`;
    label = `A map with ${jobs.length} jobs in ${FAMILIES.length} groups around the centre. Small coloured dots on the outer ring stand for each job's categories. The list beside it holds the jobs; choose By category there to list the categories.`;
    say = pl.by ? "All categories, grouped by job." : `Home. ${jobs.length} jobs in ${FAMILIES.length} groups.`;
    nodes.fams = h.fams;
  } else if (pl.kind == "job") {
    const j = pl.job, spots = ring(j.main.length, 30, j.main.length == 2 ? 90 : 0);
    nodes = j.main.map((id, i) => { const c = cats[id]; return { ...spots[i], k: "c-" + sl(c.name), href: "#c-" + sl(c.name), name: c.name, sub: many(catCount.get(id), "repository", "repositories"), cls: "planet", tint: tint(c), size: (6 + Math.sqrt(catCount.get(id)) * .95).toFixed(2), label: `${esc(c.name)}<span class="mono">${catCount.get(id)}</span>` }; });
    extra = `<circle cx="50" cy="50" r="30"/>`;
    core = `${ic(j.icon)}<b>${esc(j.name)}</b><span>${many(jobCount(j), "repository", "repositories")}</span>`;
    label = `${j.name} in the centre with its ${many(j.main.length, "main category", "main categories")} around it. The list beside it holds the same items.`; say = `${j.name}. ${many(j.main.length, "main category", "main categories")}.`;
  } else if (pl.kind == "cat") {
    const c = pl.cat, all = inCat(c).sort(best), top = all.slice(0, 8), spots = ring(top.length, 30);
    nodes = top.map((p, i) => ({ ...spots[i], k: "p-" + p.slug, href: "#p-" + p.slug, name: short(p, top), title: p.repo, sub: p.what, cls: "star" + (praised(p) < 2 ? " praised" : ""), tint: tint(c), size: starSize(p), label: esc(short(p, top)) }));
    extra = `<circle cx="50" cy="50" r="30"/>`;
    core = `<b>${esc(c.name)}</b><span>${many(all.length, "repository", "repositories")}</span>`;
    $("core").style.cssText = tint(c);
    label = `${c.name} in the centre with ${top.length} of its repositories around it: reviewed ones first, then the most starred. The list beside it holds all of them.`; say = `${c.name}. ${many(all.length, "repository", "repositories")}.`;
    upTo = hrefOf(parentOf(pl));
  } else {
    const p = pl.p, near = [...new Set([...related(p), ...projects.filter(o => o.owner == p.owner && o !== p), ...inCat(cats[p.cat]).filter(o => o !== p).sort(best)])].slice(0, 6), spots = ring(near.length, 30);
    nodes = near.map((o, i) => ({ ...spots[i], k: "p-" + o.slug, href: "#p-" + o.slug, name: short(o, near), title: o.repo, sub: o.what, cls: "star" + (praised(o) < 2 ? " praised" : ""), tint: tint(cats[o.cat]), size: starSize(o), label: esc(short(o, near)) }));
    extra = near.length ? `<circle cx="50" cy="50" r="30"/>` : "";
    core = `<span>${esc(p.owner)}</span><b class="mono">${esc(p.name)}</b><span>${fmt(starsOf(p))} stars</span>`;
    $("core").style.cssText = tint(cats[p.cat]);
    label = `${p.repo} in the centre${near.length ? ` with ${many(near.length, "repository", "repositories")} around it that are similar, by the same owner or in the same category` : ""}. The list beside it holds the record.`; say = p.repo + ".";
    upTo = hrefOf(parentOf(pl));
  }
  if (pl.kind == "home" || pl.kind == "job") $("core").style.cssText = "";
  const moving = !first && moved && !samePicture && performance.now() - lastPointer < 900;    // keyboard moves and first paint get no animation (emilkowalski: frequency rule)
  $("sky").className = "sky at-" + pl.kind + (moving ? " moving" : "") + ($("sky").classList.contains("still") ? " still" : "");
  $("sky").setAttribute("aria-label", label);
  $("rings").innerHTML = extra;
  $("bodies").innerHTML = nodes.map((o, i) => node(o, pl.kind == "home" ? 0 : i, dir)).join("") + (nodes.fams || []).map(f => `<span class="fam" style="left:${f.xy[0].toFixed(2)}%;top:${f.xy[1].toFixed(2)}%">${esc(f.name)}</span>`).join("");
  if (pl.kind != "home") core = `<span class="bk">${ic("arrow-left")}Back</span>` + core;
  $("core").innerHTML = coreRest = core; $("core").href = upTo;
  $("skycap").textContent = pl.kind == "home" ? "" : pl.kind == "job" ? pl.job.name : pl.kind == "cat" ? pl.cat.name : pl.p.repo;
  const panel = $("guide");
  if (pl.kind == "repo") {
    panel.innerHTML = trail(pl) + `<div class="sheet" id="sheet">${sheet(pl.p)}</div>`;
    const t = $("dlg-title"); t.id = "h-space"; t.tabIndex = -1;
    liveButton(pl.p); $("briefbtn").onclick = () => copyText(brief(pl.p), $("briefmsg"), "Copied. Paste it into your AI.");
  } else panel.innerHTML = trail(pl) + (pl.kind == "home" ? panelHome(pl) : pl.kind == "job" ? panelJob(pl.job) : panelCat(pl.cat));
  document.title = (pl.kind == "home" ? "Center of Gravity: AI on GitHub, in one place" : (pl.kind == "job" ? pl.job.name : pl.kind == "cat" ? pl.cat.name : pl.p.repo) + " - Center of Gravity");
  if (first || !moved) return;
  $("where").textContent = say;                           // tells screen readers where they landed
  if (!back) { if (matchMedia("(max-width:899px)").matches) $("view-space").scrollIntoView(); else scrollTo(0, 0); }
  $("h-space").focus({ preventScroll: true });
}

/* ---- pointer extras: the sky and the list light each other up; the centre reads out what is under the pointer ---- */
function light(k) {
  if (k == lit) return; lit = k;                          // nothing to do while the pointer stays on the same thing
  document.querySelectorAll("#view-space .hot").forEach(e => e.classList.remove("hot"));
  const c = $("core"); if (!k) { c.innerHTML = coreRest; return; }
  let name = "", sub = "";
  document.querySelectorAll("#view-space [data-k]").forEach(e => { if (e.dataset.k == k) { e.classList.add("hot"); if (e.dataset.n) { name = e.dataset.n; sub = e.dataset.s; } } });
  c.innerHTML = name ? `<b>${esc(name)}</b><span>${esc(sub)}</span>` : coreRest;
}
const vs = $("view-space");
vs.addEventListener("pointerover", e => { if (e.target.closest("#core")) return; const a = e.target.closest("[data-k]"); light(a ? a.dataset.k : ""); });
vs.addEventListener("pointerleave", () => light(""));
vs.addEventListener("focusin", e => { const a = e.target.closest("[data-k]"); light(a ? a.dataset.k : ""); });
vs.addEventListener("pointerdown", () => { lastPointer = performance.now(); });
vs.addEventListener("click", e => {
  if (e.detail > 1 && e.target.closest("#sky")) { e.preventDefault(); return; }   // a double click must not travel two steps
  const f = e.target.closest("[data-flt]"); if (!f || !here || here.kind != "cat") return;
  catFilter[f.dataset.flt] = !catFilter[f.dataset.flt]; f.setAttribute("aria-pressed", catFilter[f.dataset.flt]); $("catlist").innerHTML = catList(here.cat);
  $("where").textContent = many($("catlist").querySelectorAll(".prow").length, "repository", "repositories") + " shown.";
});

/* ---- the slow turning sky: one decoration layer, with an off switch that is remembered ---- */
(function () {
  let s = 11; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, dots = [];
  for (let i = 0; i < 80; i++) { const [x, y] = at(rnd() * 360, 14 + 35 * Math.sqrt(rnd())), big = rnd() < .18; dots.push(`<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="${big ? .34 : .16}" opacity="${(big ? .75 : .3 + rnd() * .35).toFixed(2)}"/>`); }
  $("dust").innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true">${dots.join("")}</svg>`;
  let off = false; try { off = localStorage.getItem("cog-still") == "1"; } catch (e) {}
  const paint = () => {
    $("sky").classList.toggle("still", off); $("pausebtn").setAttribute("aria-pressed", off);
    $("pauselabel").textContent = off ? "Let the stars turn" : "Stop the stars turning"; $("pauseicon").setAttribute("href", off ? "#i-play" : "#i-pause");
    $("pausebtn").hidden = still.matches;
  };
  $("pausebtn").onclick = () => { off = !off; try { localStorage.setItem("cog-still", off ? "1" : "0"); } catch (e) {} paint(); };
  still.addEventListener("change", paint); paint();
})();
