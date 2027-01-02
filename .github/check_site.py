"""Run on the local checkout, or pass the deployed portfolio URL for a smoke check."""
import os
from pathlib import Path
import sys
from urllib.parse import urljoin
from playwright.sync_api import expect, sync_playwright

SITE = "https://builtbyshailendra.github.io/"
INDEX = Path(__file__).resolve().parents[1] / "index.html"
LOCAL = "http://portfolio.test/"
START = sys.argv[1] if len(sys.argv) == 2 else LOCAL
DEMOS = {
    "policy-replay/", "write-witness/lab.html", "outage-museum/", "200-but-wrong/",
    "drop-test/", "receipt-please/", "renewal-desk/", "approve-once/",
}
WIDTHS = (320, 360, 375, 390, 435, 600, 768, 1280)


def serve_fixture(route):
    name = route.request.url.removeprefix(LOCAL) or "index.html"
    path = (INDEX.parent / name).resolve()
    if path.parent != INDEX.parent or not path.is_file() or path.suffix not in {".css", ".woff2", ".html", ".js", ".png"}:
        route.abort()
        return
    route.fulfill(path=path)


def open_site(browser, touch=False):
    page = browser.new_page(has_touch=touch, is_mobile=touch)
    issues = []
    page.on("pageerror", lambda error: issues.append(str(error)))
    page.on("requestfailed", lambda request: issues.append(request.url))
    if START == LOCAL:
        # Give preloaded fonts the same origin as their page, like GitHub Pages.
        page.route("**/*", serve_fixture)
    page.goto(START)
    page.evaluate("document.fonts.ready")
    assert not issues, issues
    return page, issues


def check_navigation(page):
    links = page.locator("a[href]").evaluate_all("links => links.map(a=>a.getAttribute('href'))")
    expected = {urljoin(SITE, path) for path in DEMOS}
    resolved = {urljoin(SITE, url) for url in links}
    assert expected <= resolved, expected - resolved
    for link in links:
        if link.startswith("#"):
            assert page.locator(link).count() == 1, link
    assert page.locator("#start .note").count() == 2
    assert page.locator(".desk .object").count() == 6
    assert page.locator(".desk .object:not([aria-label])").count() == 0


def check_links_at_touch_widths(page):
    for width in WIDTHS:
        page.set_viewport_size({"width": width, "height": 900})
        for index in [1, 2, 3, 4, 0]:
            page.locator("#fault").select_option(index=index)
            expect(page.locator("#blind")).to_have_text("1 refund" if index else "2 refunds")
            expect(page.locator("#careful")).to_have_text("1 refund")
            if index in (0, 4):
                expect(page.locator("#outcome")).to_contain_text("review")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (width, index)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), width
        links = page.locator("header .links a,#start .actions a")
        bounds = links.evaluate_all("""links => links.map(a=>{
            const box = a.getBoundingClientRect();
            return [a.innerText,box.width,box.height];
        })""")
        assert len(bounds) == 8 and all(min(w, h) >= 44 for _, w, h in bounds), (width, bounds)
    page.locator('a[href="#start"]').first.tap()
    expect(page.locator("#start")).to_be_in_viewport()


def check_movement(page):
    reset = page.locator("#reset")
    for width in (1240, 720, 375):
        page.set_viewport_size({"width": width, "height": 800})
        for index, exhibit in enumerate(page.locator(".object").all()):
            exhibit.evaluate("el => el.scrollIntoView({block:'center',behavior:'instant'})")
            page.evaluate("new Promise(f=>requestAnimationFrame(()=>requestAnimationFrame(()=>f())))")
            box = exhibit.bounding_box()
            x, y = box["x"] + box["width"]/2, box["y"] + box["height"]/2
            page.mouse.move(x, y)
            page.mouse.down()
            page.mouse.move(width - 2, y + 40, steps=4)
            page.mouse.up()
            expect(reset).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (width, index)
            if index % 2:
                reset.click()
            else:
                page.keyboard.press("Escape")
            expect(reset).to_be_hidden()
            assert exhibit.evaluate("el => !el.style.translate && !el.style.zIndex")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
        touch, touch_errors = open_site(browser, touch=True)
        check_navigation(touch)
        check_links_at_touch_widths(touch)
        desktop, errors = open_site(browser)
        check_movement(desktop)
        assert not touch_errors and not errors, (touch_errors, errors)
        browser.close()
    print("Eight demo destinations, anchor targets, eight touch widths and six exhibits passed.")
