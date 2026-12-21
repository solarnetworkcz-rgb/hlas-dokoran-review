#!/usr/bin/env python3
"""Optional Playwright smoke check. Requires Python package playwright + Chromium."""
from playwright.sync_api import sync_playwright
from os import environ
import json

URL = "http://127.0.0.1:8765/prototype/"

with sync_playwright() as p:
    executable = environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(headless=True, executable_path=executable, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    console_errors = []
    page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
    page.on("pageerror", lambda error: console_errors.append(str(error)))
    response = page.goto(URL, wait_until="domcontentloaded")
    assert response and response.status == 200, "prototype must return HTTP 200"
    assert page.title()
    assert page.locator("main").count() == 1
    assert page.locator("nav a").count() >= 8
    for anchor in ("theta", "akce", "galerie", "kontakt"):
        assert page.locator(f'nav a[href="#{anchor}"]').count() == 1
        assert page.locator(f"#{anchor}").count() == 1
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "desktop overflow"
    assert page.locator("#event-empty").inner_text() == "Ověřené budoucí termíny zatím nejsou zveřejněny."
    page.route("**/content/events.json", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body=json.dumps([
            {"id": "future", "title": "Ověřená akce", "startAt": "2099-06-01T18:00:00+02:00", "timezone": "Europe/Prague", "status": "published"},
            {"id": "draft", "title": "Skrytý návrh", "startAt": "2099-06-02T18:00:00+02:00", "timezone": "Europe/Prague", "status": "draft"},
            {"id": "cancelled", "title": "Zrušená akce", "startAt": "2099-06-02T19:00:00+02:00", "timezone": "Europe/Prague", "status": "cancelled"},
            {"id": "past", "title": "Archivní akce", "startAt": "2000-06-01T18:00:00+02:00", "timezone": "Europe/Prague", "status": "published"},
            {"id": "markup", "title": "<img src=x onerror=alert(1)>", "startAt": "2099-06-03T18:00:00+02:00", "timezone": "Europe/Prague", "status": "published"},
            {"id": "unsafe-link", "title": "Nebezpečný odkaz", "startAt": "2099-06-04T18:00:00+02:00", "timezone": "Europe/Prague", "status": "published", "detailsUrl": "javascript:alert(1)"},
        ]),
    ))
    page.reload(wait_until="domcontentloaded")
    assert page.locator("#event-list").inner_text().find("Ověřená akce") >= 0
    assert page.locator("#event-list").inner_text().find("Skrytý návrh") == -1
    assert page.locator("#event-list").inner_text().find("Zrušená akce") == -1
    assert page.locator("#event-list").inner_text().find("Archiv akcí") == -1
    assert page.locator("#event-list").locator("img").count() == 0
    assert page.locator("#event-list").inner_text().find("Nebezpečný odkaz") == -1
    assert page.get_by_role("heading", name="Archiv akcí").count() == 1
    assert page.get_by_role("list", name="Archiv zveřejněných akcí").inner_text().find("Archivní akce") >= 0
    page.keyboard.press("Tab")
    assert page.locator(":focus").inner_text() == "Přeskočit na obsah"
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "mobile overflow"
    assert not console_errors, f"browser console errors: {console_errors}"
    print("PASS: HTTP, navigation, keyboard, desktop/mobile layout, event visibility/archive and text-safe rendering")
    browser.close()
