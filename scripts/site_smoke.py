#!/usr/bin/env python3
"""Browser smoke test for the built Astro site."""
from os import environ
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
    "/archiv/",
    "/kontakt/",
    "/404.html",
]
THEMES = {
    "original": "Jemný",
    "editorial": "Editorial",
    "atelier": "Ateliér",
}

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
        local_refs = page.locator("[href], [src], [poster]").evaluate_all(
            "elements => elements.flatMap(element => ['href', 'src', 'poster'] "
            ".map(attribute => element.getAttribute(attribute)).filter(Boolean) "
            ".map(value => new URL(value, location.href)) "
            ".filter(url => url.origin === location.origin) "
            ".map(url => url.pathname + url.search))",
        )
        internal_links = page.locator("a[href]").evaluate_all(
            "links => links.map(link => new URL(link.href)) "
            ".filter(url => url.origin === location.origin) "
            ".map(url => ({ path: url.pathname, query: url.search.slice(1), "
            "fragment: decodeURIComponent(url.hash.slice(1)) }))"
        )
        for reference in local_refs:
            local_targets.add(reference or "/")
        for link in internal_links:
            target = link["path"] or "/"
            if link["query"]:
                target += f"?{link['query']}"
            local_targets.add(target)
            if link["fragment"]:
                fragment_targets.add((link["path"] or "/", link["query"], link["fragment"]))

    page.goto(BASE_URL + "/", wait_until="domcontentloaded")
    nav = page.get_by_role("navigation", name="Hlavní navigace")
    assert nav.get_by_role("link").count() == 5
    nav_targets = nav.locator("a").evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert nav_targets == ["/o-mne/", "/prace-s-hlasem/", "/akce/", "/hudba/", "/kontakt/"], f"navigation route mismatch: {nav_targets}"
    footer_nav = page.get_by_role("navigation", name="Všechny stránky")
    footer_targets = footer_nav.locator("a").evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert set(footer_targets) == set(ROUTES[:9]), f"footer route mismatch: {footer_targets}"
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
        reset_path = "/o-mne/" if path == "/" else "/"
        page.goto(BASE_URL + reset_path, wait_until="domcontentloaded")
        response = page.goto(BASE_URL + target, wait_until="domcontentloaded")
        assert response and response.status == 200, f"deep link {target} must return HTTP 200"
        exists = page.evaluate(
            "id => Boolean(document.getElementById(id) || document.getElementsByName(id).length)",
            fragment,
        )
        assert exists, f"deep link fragment #{fragment} must exist on {path}"
    page.goto(BASE_URL + "/", wait_until="domcontentloaded")
    page.keyboard.press("Tab")
    assert page.locator(":focus").inner_text() == "Přeskočit na obsah"
    assert page.get_by_role("heading", name="Objevte svůj hlas. Otevřete svůj svět.").count() == 1
    assert page.get_by_text("žádná potvrzená budoucí akce").count() == 1

    page.goto(BASE_URL + "/archiv/", wait_until="domcontentloaded")
    assert page.get_by_role("heading", name="Archiv Hlasu Dokořán").count() == 1
    assert page.locator("#archive-count").inner_text() == "63 původních záznamů"
    assert page.locator("#archive-results a.archive-card").count() == 63, "all 63 original records must be discoverable"
    assert page.get_by_role("combobox", name="Zobrazit téma").locator("option").count() == 8, "all seven curated archive topics must load"
    page.locator("#archive-topic").select_option("events")
    event_count = page.locator("#archive-results a.archive-card").count()
    assert 0 < event_count < 63, "topic filter must narrow the archive"
    page.locator("#archive-topic").select_option("")
    assert page.locator("#archive-results a.archive-card").count() == 63, "clearing the topic filter must restore all records"
    first_archive_link = page.locator("#archive-results a.archive-card").first
    first_archive_link.click()
    assert page.locator("#archive-article").is_visible(), "archive card must open its record"
    assert page.get_by_role("link", name="← Zpět do archivu").count() == 1
    page.goto(BASE_URL + "/archiv/?id=999", wait_until="domcontentloaded")
    assert page.get_by_text("Tento záznam v archivu není.").count() == 1

    for theme, label in THEMES.items():
        response = page.goto(BASE_URL + f"/?style={theme}", wait_until="domcontentloaded")
        assert response and response.status == 200, f"direct {theme} style URL must return HTTP 200"
        assert page.locator("html").get_attribute("data-theme") == theme, f"direct {theme} style must apply before render"
        assert page.locator(f'[data-theme-choice="{theme}"]').get_attribute("aria-pressed") == "true", f"{theme} must be announced as selected"
        assert page.locator("#theme-switcher-current").inner_text() == label, f"theme summary must show {label}"

    page.evaluate("localStorage.setItem('mon-akirah-style', 'atelier')")
    page.goto(BASE_URL + "/?style=editorial", wait_until="domcontentloaded")
    assert page.locator("html").get_attribute("data-theme") == "editorial", "direct style must take precedence over a saved style"
    page.goto(BASE_URL + "/?style=original", wait_until="domcontentloaded")
    page.locator(".theme-switcher summary").click()
    page.locator('[data-theme-choice="atelier"]').click()
    assert page.locator("html").get_attribute("data-theme") == "atelier", "theme choice must apply immediately"
    assert page.evaluate("localStorage.getItem('mon-akirah-style')") == "atelier", "theme choice must persist"
    assert page.url.endswith("?style=atelier"), "selected style should have a shareable URL"
    assert not page.locator(".theme-switcher").evaluate("element => element.open"), "theme panel should close after selection"
    page.get_by_role("navigation", name="Hlavní navigace").get_by_role("link", name="Akce").click()
    assert page.locator("html").get_attribute("data-theme") == "atelier", "theme choice must persist between routes"

    page.set_viewport_size({"width": 320, "height": 800})
    for theme in THEMES:
        for route in ROUTES:
            response = page.goto(BASE_URL + route + f"?style={theme}", wait_until="domcontentloaded")
            assert response and response.status == 200, f"{route} must render with {theme} at a narrow viewport"
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"320px overflow on {route} ({theme})"
    page.goto(BASE_URL + "/?style=atelier", wait_until="domcontentloaded")
    page.locator(".theme-switcher summary").click()
    panel = page.locator(".theme-switcher__panel").bounding_box()
    assert panel and panel["x"] >= 0 and panel["x"] + panel["width"] <= 320, "theme panel must remain inside a 320px viewport"

    assert not errors, f"browser console errors: {errors}"
    browser.close()

print(
    f"PASS: ten routes, {len(local_targets)} local links/assets, {len(fragment_targets)} deep links, "
    "headings, navigation, keyboard, noindex, three persistent themes at 320px, and no browser errors"
)
