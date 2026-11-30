"""Run from repo: pip install playwright; playwright install chromium; python scripts/test-demo.py."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os, threading

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
pages = [""] + [str(p.parent.relative_to(root)) + "/" for p in root.glob("*/index.html")]
try:
    assert len(pages) == 11, pages
    with sync_playwright() as p:
        opts = {"headless": True, "args": ["--no-sandbox"]}
        if os.getenv("CHROMIUM_PATH"):
            opts["executable_path"] = os.environ["CHROMIUM_PATH"]
        browser = p.chromium.launch(**opts)
        for width, height in [(320, 700), (390, 844), (1440, 1000)]:
            for path in pages:
                page = browser.new_page(viewport={"width": width, "height": height}, reduced_motion="reduce")
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                # External photographs are not under the control of this repository.
                page.route("https://**/*", lambda route: route.abort())
                page.goto(base + path, wait_until="load")
                assert page.locator("h1").count() == 1, path
                assert page.locator(".demo, .hot, [data-point], #point-dialog, #info-dialog").count() == 0, path
                assert page.locator("header .brand-logo").evaluate("(e) => e.complete && e.naturalWidth > 0"), path
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
                if width < 760:
                    page.locator("#menu").click()
                    assert page.locator("#mobile-menu").is_visible()
                    page.keyboard.press("Escape")
                    assert not page.locator("#mobile-menu").is_visible()
                if not path:
                    assert page.locator("a.service-link").count() == 10
                    page.locator('[data-color="Grafiet"]').click()
                    assert "Grafiet" in page.locator("#color-label").inner_text()
                    page.locator("[name=name]").fill("Demo")
                    page.locator("[name=email]").fill("demo@example.com")
                    page.locator("[name=postcode]").fill("6003 DB")
                    page.locator("[name=service]").select_option("Kozijnen")
                    page.locator("[name=message]").fill("Test")
                    page.locator('#quote [type=submit]').click()
                    assert "niet verstuurd" in page.locator("#form-status").inner_text()
                assert not errors, (width, path, errors)
                page.close()
        browser.close()
    print("All 33 page/viewport checks passed (external photographs excluded).")
finally:
    server.shutdown()
