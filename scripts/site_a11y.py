#!/usr/bin/env python3
"""Run axe-core WCAG checks against every built route."""
from pathlib import Path
from os import environ
from playwright.sync_api import sync_playwright

BASE_URL = environ.get("SITE_SMOKE_URL", "http://127.0.0.1:8766")
ROOT = Path(__file__).resolve().parents[1]
AXE_SCRIPT = ROOT / "site" / "node_modules" / "axe-core" / "axe.min.js"
ROUTES = [
    "/",
    "/o-mne/",
    "/prace-s-hlasem/",
    "/akce/",
    "/hudba/",
    "/archiv/",
    "/theta-healing/",
    "/galerie/",
    "/kontakt/",
    "/404.html",
]
THEMES = ("original", "editorial", "atelier")

if not AXE_SCRIPT.is_file():
    raise SystemExit(f"axe-core is missing: {AXE_SCRIPT}")

issues = []
with sync_playwright() as p:
    executable = environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(headless=True, executable_path=executable, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    for theme in THEMES:
        for route in ROUTES:
            response = page.goto(BASE_URL + route + f"?style={theme}", wait_until="domcontentloaded")
            assert response and response.status == 200, f"{route} ({theme}) must return HTTP 200"
            page.add_script_tag(path=str(AXE_SCRIPT))
            result = page.evaluate("""async () => await axe.run(document, {
              runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }
            })""")
            for violation in result["violations"]:
                for node in violation["nodes"]:
                    summary = node.get("failureSummary") or violation["help"]
                    issues.append(
                        f"{route} ({theme}): {violation['id']} ({violation['impact']}) "
                        f"at {', '.join(node['target'])}: {summary}"
                    )

            if route == "/galerie/":
                page.locator(".restored-photo > a").first.click()
                page.locator("#gallery-lightbox").wait_for(state="visible")
                result = page.evaluate("""async () => await axe.run(document, {
                  runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }
                })""")
                for violation in result["violations"]:
                    for node in violation["nodes"]:
                        issues.append(f"{route} ({theme}, lightbox): {violation['id']} at {node['target']}")
                page.locator("[data-gallery-close]").click()
            if route == "/":
                page.locator(".main-nav-more summary").click()
                nav_result = page.evaluate("""async () => await axe.run(document, {
                  runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }
                })""")
                for violation in nav_result["violations"]:
                    for node in violation["nodes"]:
                        summary = node.get("failureSummary") or violation["help"]
                        issues.append(
                            f"{route} (secondary navigation open): {violation['id']} ({violation['impact']}) "
                            f"at {', '.join(node['target'])}: {summary}"
                        )
                page.locator(".main-nav-more summary").click()
                page.locator(".theme-switcher summary").click()
                open_result = page.evaluate("""async () => await axe.run(document, {
                  runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }
                })""")
                for violation in open_result["violations"]:
                    for node in violation["nodes"]:
                        summary = node.get("failureSummary") or violation["help"]
                        issues.append(
                            f"{route} ({theme}, style menu open): {violation['id']} ({violation['impact']}) "
                            f"at {', '.join(node['target'])}: {summary}"
                        )
    browser.close()

if issues:
    print("FAIL: accessibility violations")
    print("\n".join(f"- {issue}" for issue in issues))
    raise SystemExit(1)

print(f"PASS: axe-core WCAG 2.1 A/AA: {len(ROUTES)} routes, {len(THEMES)} themes, open style menus, 0 violations")
