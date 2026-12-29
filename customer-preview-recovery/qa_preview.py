#!/usr/bin/env python3
"""Independent browser acceptance checks for the recovered Hlas Dokořán archive.

Requires Playwright Chromium and axe-core JavaScript file supplied by the caller.
Never starts a deployment or changes production. Run against an isolated preview.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

EXPECTED_SHA = "93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360"
INLINE_SHA = "eb52da28877b8d89d07388a2b83856ba94114f8b223ef8422651ef329ae397eb"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True, help="Local or isolated preview base URL")
    parser.add_argument("--axe", required=True, type=Path, help="Local axe.min.js path")
    parser.add_argument("--width", type=int, default=375)
    args = parser.parse_args()
    base = args.url.rstrip("/")
    if not args.axe.is_file():
        parser.error("axe-core file missing")
    with urlopen(base + "/content-original.json", timeout=30) as response:
        original = response.read()
    assert hashlib.sha256(original).hexdigest() == EXPECTED_SHA, "Original content SHA mismatch"
    with urlopen(base + "/content.json", timeout=30) as response:
        content = json.load(response)
    with urlopen(base + "/manifest.json", timeout=30) as response:
        manifest = json.load(response)
    assert len(content["records"]) == 63
    assert len({x["url"] for x in content["records"]}) == 63
    assert manifest["records"] == 63 and manifest["inlineReferences"] == 2
    assert manifest["inlineMedia"] == 1
    assert manifest["inferredLinks"] == 4, "Expected four SHA-backed historical link variants"
    with urlopen(base + "/media-map.json", timeout=30) as response:
        media_map = json.load(response)
    assert len(media_map) == 240
    assert all(value.startswith("/assets/") for value in media_map.values())
    with urlopen(base + "/assets/" + INLINE_SHA + ".jpg", timeout=30) as response:
        assert hashlib.sha256(response.read()).hexdigest() == INLINE_SHA

    errors, findings, overflow, empty = [], [], [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": args.width, "height": 800})
        page.on("pageerror", lambda error: errors.append(str(error)))
        routes = ["/", "/?view=archiv", "/?view=media"]
        routes.extend(f"/?view=archiv&id={i}" for i in range(63))
        for route in routes:
            page.goto(base + route, wait_until="domcontentloaded", timeout=30000)
            page.locator("main h1").first.wait_for(state="attached", timeout=12000)
            page.add_script_tag(path=str(args.axe.resolve()))
            audit = page.evaluate("""async () => await axe.run(document, {
                runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}
            })""")
            if audit["violations"]:
                findings.append((route, [v["id"] for v in audit["violations"]]))
            if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                overflow.append(route)
            if "id=" in route:
                if not page.locator(".article-body").inner_text().strip() and not page.locator(".article-body img").count():
                    empty.append(route)
                if page.locator(".article-body img:not([src])").count():
                    findings.append((route, ["image-without-src"]))
            if route.endswith("id=60") or route.endswith("id=61"):
                image = page.locator(".article-body img").first
                assert image.get_attribute("src") == "/assets/" + INLINE_SHA + ".jpg"
                assert image.evaluate("(e) => new Promise(resolve => { if(e.complete) return resolve(e.naturalWidth); e.onload=()=>resolve(e.naturalWidth);e.onerror=()=>resolve(-1)})") == 1196
        browser.close()
    print(json.dumps({"routes": len(routes), "width": args.width, "axe_findings": findings,
                      "overflow": overflow, "empty_articles": empty, "js_errors": errors},
                     ensure_ascii=False))
    assert not findings and not overflow and not empty and not errors
    print("G3_RECOVERY_QA_PASS")


if __name__ == "__main__":
    main()
