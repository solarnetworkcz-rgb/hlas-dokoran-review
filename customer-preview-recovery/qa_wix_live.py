#!/usr/bin/env python3
"""Low-rate, read-only smoke validation of the Wix alternate customer preview.

Requirements: Python Playwright with Chromium, local axe-core.min.js file.
Never performs a deployment, publishing or production operation.
"""
import argparse
import hashlib
import json
import time
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

DEFAULT_BASE = "https://headless-dttvwrkgzxl-cestyhvezd-140a.wix-site-host.com"
DATA_URL = "https://9828643d-d2ec-4d6c-ac45-a72209059638.usrfiles.com/ugd/dacc44_69618ae6c8ac4ef8ba8f365f56d1b810.json"
SOURCE_SHA = "93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360"
ROUTES = ("/", "/?view=archiv", "/?view=archiv&id=60",
          "/?view=archiv&id=61", "/?view=media")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default=DEFAULT_BASE)
    parser.add_argument("--axe", required=True, help="Local axe-core JS file")
    parser.add_argument("--width", type=int, default=375)
    parser.add_argument("--delay", type=float, default=1.5)
    args = parser.parse_args()
    with urlopen(DATA_URL, timeout=30) as response:
        original = response.read()
    assert hashlib.sha256(original).hexdigest() == SOURCE_SHA, "Original archive digest mismatch"
    assert len(json.loads(original)["records"]) == 63, "Record count mismatch"

    results, errors, bad_http = [], [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": args.width, "height": 800})
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("response", lambda r: bad_http.append((r.status, r.url))
                if r.status >= 400 and r.url.startswith(args.base) else None)
        for route in ROUTES:
            response = page.goto(args.base + route, wait_until="domcontentloaded", timeout=25000)
            assert response and response.status == 200, f"HTTP failure: {route}"
            page.locator("main h1").first.wait_for(timeout=15000)
            page.add_script_tag(path=args.axe)
            violations = page.evaluate("""
                async () => (await axe.run(document, {runOnly: {
                  type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']
                }})).violations.map(v => v.id)
            """)
            assert not violations, f"Accessibility: {route}: {violations}"
            assert not page.evaluate("document.documentElement.scrollWidth > innerWidth"), f"Overflow: {route}"
            if route.endswith(("60", "61")):
                image = page.locator(".article-body img").first
                assert image.count() == 1
                assert image.evaluate("(e) => e.complete && e.naturalWidth === 1196"), "Inline JPEG not decoded"
            if route.endswith("media"):
                ready = page.evaluate("Object.values(wixMedia).filter(Boolean).length")
                assert ready >= 78, f"Only {ready} Wix images in deployed map"
            results.append(route)
            time.sleep(max(args.delay, 0.5))
        browser.close()
    assert not errors, f"JS errors: {errors[:3]}"
    assert not bad_http, f"HTTP errors on preview: {bad_http[:3]}"
    print(json.dumps({"result": "PASS", "routes": len(results), "width": args.width,
                      "wix_map_minimum": 78, "source_sha": SOURCE_SHA},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
