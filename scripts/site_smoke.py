#!/usr/bin/env python3
"""Browser smoke test for the built Astro site."""
from os import environ
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

BASE_URL = environ.get("SITE_SMOKE_URL", "http://127.0.0.1:8766")
ROUTES = [
    "/",
    "/o-mne/",
    "/prace-s-hlasem/",
    "/akce/",
    "/hudba/",
    "/theta-healing/",
    "/galerie/",
    "/kontakt/",
    "/404.html",
]

with sync_playwright() as p:
    executable = environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(headless=True, executable_path=executable, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    local_targets = set()
    fragment_targets = set()
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    page.on("pageerror", lambda error: errors.append(str(error)))

    for route in ROUTES:
        response = page.goto(BASE_URL + route, wait_until="domcontentloaded")
        assert response and response.status == 200, f"{route} must return HTTP 200"
        assert page.locator("main").count() == 1, f"{route} must have one main landmark"
        assert page.locator("h1").count() == 1, f"{route} must have one page heading"
        assert page.locator('meta[name="robots"]').get_attribute("content") == "noindex,nofollow"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"desktop overflow on {route}"
        local_refs = page.locator("[href^='/'], [src^='/'], [poster^='/']").evaluate_all(
            "elements => elements.flatMap(element => ['href', 'src', 'poster'] "
            ".map(attribute => element.getAttribute(attribute)) "
            ".filter(value => value && value.startsWith('/')))",
        )
        internal_links = page.locator("a[href^='/']").evaluate_all(
            "links => links.map(link => link.getAttribute('href'))"
        )
        for reference in local_refs:
            parsed = urlsplit(reference)
            target = parsed.path or "/"
            if parsed.query:
                target += f"?{parsed.query}"
            local_targets.add(target)
        for reference in internal_links:
            parsed = urlsplit(reference)
            if parsed.fragment:
                fragment_targets.add((parsed.path or "/", parsed.query, parsed.fragment))

    page.goto(BASE_URL + "/", wait_until="domcontentloaded")
    nav = page.get_by_role("navigation", name="Hlavní navigace")
    assert nav.get_by_role("link").count() == 8
    nav_targets = nav.locator("a").evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert set(nav_targets) == set(ROUTES[:8]), f"navigation route mismatch: {nav_targets}"
    offer_headings = page.locator(".offer-card h3").all_text_contents()
    assert offer_headings == [
        "Individuální práce s hlasem",
        "Hlasové dílny a kruhy",
        "Hudba a koncerty",
    ], f"home offer groups must match the Figma concept: {offer_headings}"
    for target in sorted(local_targets):
        response = page.request.get(BASE_URL + target)
        assert response.status == 200, f"local link or asset {target} must return HTTP 200"
    for path, query, fragment in sorted(fragment_targets):
        target = path + (f"?{query}" if query else "") + f"#{fragment}"
        response = page.goto(BASE_URL + target, wait_until="domcontentloaded")
        assert response and response.status == 200, f"deep link {target} must return HTTP 200"
        exists = page.evaluate(
            "id => Boolean(document.getElementById(id) || document.getElementsByName(id).length)",
            fragment,
        )
        assert exists, f"deep link fragment #{fragment} must exist on {path}"
    page.keyboard.press("Tab")
    assert page.locator(":focus").inner_text() == "Přeskočit na obsah"
    assert page.get_by_role("heading", name="Objevte svůj hlas. Otevřete svůj svět.").count() == 1
    assert page.get_by_text("Aktuální termíny zatím ověřujeme.").count() == 1

    page.set_viewport_size({"width": 390, "height": 844})
    for route in ROUTES:
        page.goto(BASE_URL + route, wait_until="domcontentloaded")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"mobile overflow on {route}"

    assert not errors, f"browser console errors: {errors}"
    browser.close()

print(
    f"PASS: nine routes, {len(local_targets)} local links/assets, {len(fragment_targets)} deep links, "
    "headings, navigation, keyboard, noindex, desktop/mobile layout and no browser errors"
)
