#!/usr/bin/env python3
"""Checks the built page in a real browser (Chrome through Playwright). Optional: it needs both installed, so it is not part of init.sh.
Serves site/dist on 127.0.0.1, blocks every other address, and prints one JSON report. Usage: python3 tests/browser_check.py [folder for pictures]"""
import functools, http.server, json, os, sys, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shots = sys.argv[1] if len(sys.argv) > 1 else None
Quiet = type("Quiet", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=os.path.join(ROOT, "site", "dist")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:%d/index.html" % srv.server_port
out, fails = {}, []
def check(name, ok, detail=""):
    out[name] = {"pass": bool(ok), "detail": detail}
    if not ok: fails.append(name)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-background-networking", "--disable-component-update", "--no-first-run", "--disable-sync"])
    def page(w=1280, h=720, **kw):
        kw.setdefault("color_scheme", "dark"); ctx = b.new_context(viewport={"width": w, "height": h}, **kw); pg = ctx.new_page(); pg.errs = []
        pg.on("pageerror", lambda e: pg.errs.append(str(e)[:200]))
        pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("http://127.0.0.1:") else r.abort())
        return pg
    snap = lambda pg, name: shots and pg.screenshot(path=os.path.join(shots, name + ".png"))
    pg = page(); pg.goto(BASE); pg.wait_for_timeout(400)
    check("home: 11 jobs and 33 category dots in the sky", pg.locator("#bodies .job").count() == 11 and pg.locator("#bodies .moon").count() == 33, "%d jobs, %d dots" % (pg.locator("#bodies .job").count(), pg.locator("#bodies .moon").count()))
    check("home: the list holds the same 11 jobs", pg.locator("#guide .prow").count() == 11)
    check("home: nothing in the sky takes keyboard focus, and no button sits inside the picture", pg.locator("#sky a:not([tabindex='-1'])").count() == 0 and pg.locator("#sky button").count() == 0)
    check("home: headline, sentence and choices visible without scrolling at 1280 by 720", pg.locator("#guide .seg").bounding_box()["y"] < 720)
    snap(pg, "home-dark-1280")
    pg.locator("#bodies .job").first.click(); pg.wait_for_timeout(60)
    check("pointer: clicking a job in the sky travels to it, with motion", pg.evaluate("location.hash").startswith("#j-") and "moving" in pg.get_attribute("#sky", "class"), pg.evaluate("location.hash"))
    check("after travel: focus is on the new title", pg.evaluate("document.activeElement.id") == "h-space")
    check("after travel: the place is announced", len(pg.inner_text("#where")) > 3, pg.inner_text("#where"))
    pg.wait_for_timeout(500); snap(pg, "job-dark-1280")
    pg.wait_for_timeout(1000); pg.keyboard.press("Tab")                          # from the title to the first category row
    check("keyboard: Tab from the title lands on the first row of the list", pg.evaluate("document.activeElement.classList.contains('prow')"))
    pg.keyboard.press("Enter"); pg.wait_for_timeout(120)
    check("keyboard: Enter on a row travels, without motion", pg.evaluate("location.hash").startswith("#c-") and "moving" not in pg.get_attribute("#sky", "class"), pg.evaluate("location.hash"))
    check("category: at most 8 named stars", pg.locator("#bodies .star").count() <= 8, str(pg.locator("#bodies .star").count()))
    snap(pg, "category-dark-1280")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(120)
    check("keyboard: Escape goes back one step", pg.evaluate("location.hash").startswith("#j-"))
    pg.go_back(); pg.wait_for_timeout(120)
    check("browser Back returns to the category", pg.evaluate("location.hash").startswith("#c-"))
    pg.goto(BASE + "#p-pbakaus-impeccable"); pg.wait_for_timeout(300)
    check("repository: record opens in the guide, not in a window", pg.locator("#guide #sheet").count() == 1 and pg.locator("dialog[open]").count() == 0)
    check("repository: trail has four steps", pg.locator(".trail li").count() == 4)
    snap(pg, "repository-dark-1280")
    pg.goto(BASE + "#j-%22%3E%3Cimg%20src%3Dx%20onerror%3Dwindow.hacked%3D1%3E"); pg.wait_for_timeout(200)
    check("a hostile address shows home and writes nothing into the page", pg.evaluate("window.hacked") is None and pg.locator("#guide img").count() == 0 and pg.locator("#bodies .job").count() == 11)
    check("no script error on any view", not pg.errs, "; ".join(pg.errs))
    pg.goto(BASE); pg.wait_for_timeout(200); pg.click("#keysbtn"); pg.check("#keysoff"); pg.click("#keys-x"); before = pg.get_attribute("html", "data-theme"); pg.keyboard.press("t")
    check("single-key shortcuts can be turned off", pg.get_attribute("html", "data-theme") == before)
    pg.evaluate("localStorage.removeItem('cog-keys-off')")
    pg.set_viewport_size({"width": 1024, "height": 768}); pg.goto(BASE + "#space"); pg.reload(); pg.wait_for_timeout(300)
    check("1024 wide: job names are still shown in the sky", pg.is_visible("#bodies .job .l"), str(pg.locator("#sky").bounding_box()["width"])); snap(pg, "home-dark-1024")
    pg = page(color_scheme="light"); pg.goto(BASE); pg.wait_for_timeout(300)
    check("a visitor whose system asks for light gets the light page", pg.get_attribute("html", "data-theme") == "light"); snap(pg, "home-light-1280")
    pg.goto(BASE + "#j-developer"); pg.wait_for_timeout(300); snap(pg, "job-light-1280")
    pg = page(); pg.goto(BASE); pg.wait_for_timeout(300)
    check("a visitor whose system asks for dark gets the dark page", pg.get_attribute("html", "data-theme") == "dark")
    pg = page(reduced_motion="reduce"); pg.goto(BASE); pg.wait_for_timeout(300)
    check("reduced motion: the sky does not turn and the stop button is not needed", pg.evaluate("getComputedStyle(document.getElementById('dust')).animationName") == "none" and not pg.is_visible("#pausebtn"))
    pg = page(); pg.goto(BASE); pg.wait_for_timeout(300); pg.click("#pausebtn")
    check("the stop button pauses the turning sky and says so", pg.evaluate("getComputedStyle(document.getElementById('dust')).animationPlayState") == "paused" and pg.get_attribute("#pausebtn", "aria-pressed") == "true" and "turn" in pg.inner_text("#pauselabel"))
    for w, h, name in ((400, 860, "phone"), (320, 640, "narrow-320")):
        pg = page(w, h); pg.goto(BASE); pg.wait_for_timeout(300)
        check("%s: no sideways scrolling" % name, pg.evaluate("document.documentElement.scrollWidth") <= w, str(pg.evaluate("document.documentElement.scrollWidth")))
        snap(pg, "home-dark-%d" % w)
        pg.goto(BASE + "#j-developer"); pg.wait_for_timeout(300); snap(pg, "job-dark-%d" % w)
        check("%s job view: no sideways scrolling" % name, pg.evaluate("document.documentElement.scrollWidth") <= w)
    pg = page(640, 360); pg.goto(BASE); pg.wait_for_timeout(300)
    check("zoomed to 200% (640 by 360): no sideways scrolling and the title is on screen", pg.evaluate("document.documentElement.scrollWidth") <= 640 and pg.locator("#h-space").count() == 1)
    pg = page(java_script_enabled=False); pg.goto(BASE); pg.wait_for_timeout(200)
    txt = pg.inner_text("#guide")
    check("JavaScript off: jobs and categories are readable as text", "Developer" in txt and "Agent skills" in txt and "llms.txt" in txt); snap(pg, "home-no-javascript")
    b.close()
print(json.dumps({"passed": len(out) - len(fails), "failed": fails, "checks": out}, indent=1))
sys.exit(1 if fails else 0)
