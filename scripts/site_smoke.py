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

    # Each explicitly approved restored original must be present and decode,
    # including images below the initial viewport, without a remote fallback.
    page.goto(BASE_URL + "/galerie/", wait_until="domcontentloaded")
    images = page.locator(".restored-photo img")
    groups = page.locator(".gallery-originals-group")
    assert images.count() == 119
    assert page.locator('.restored-photo[data-asset-kind="direct"]').count() == 28
    assert page.locator('.restored-photo[data-asset-kind="full"]').count() == 91
    assert groups.count() == 27
    assert page.locator(".gallery-category").count() == 4
    refs = images.evaluate_all("images => images.map(img => img.getAttribute('src'))")
    assert len(set(refs)) == 119 and all(ref.startswith("/assets/") for ref in refs)
    for group in groups.all():
        initially_open = group.evaluate("element => element.open")
        if not initially_open:
            group.locator("summary").click()
        assert group.evaluate("element => element.open")
        for image in group.locator(".restored-photo img").all():
            image.scroll_into_view_if_needed()
            assert image.evaluate("""async img => {
              try { await img.decode(); } catch { return false; }
              const anchor = img.closest("a");
              return img.complete && img.naturalWidth > 0 && img.naturalHeight > 0 &&
                new URL(img.currentSrc).origin === location.origin && anchor &&
                new URL(anchor.href).pathname === new URL(img.currentSrc).pathname &&
                Boolean(img.alt.trim()) && img.closest("figure").hasAttribute("data-source-record");
            }"""), "every verified source image must decode and have provenance"
        if not initially_open:
            group.locator("summary").click()
            assert not group.evaluate("element => element.open")
    for width in (360, 768, 1440):
        page.set_viewport_size({"width": width, "height": 850})
        response = page.goto(BASE_URL + "/?style=original", wait_until="domcontentloaded")
        assert response and response.status == 200
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"{width}px homepage overflow"
        nav = page.get_by_role("navigation", name="Hlavní navigace")
        assert all(link.bounding_box()["height"] >= 44 for link in nav.locator(":scope > a").all()), f"{width}px primary navigation targets must be at least 44px"
        assert nav.locator("details.main-nav-more summary").bounding_box()["height"] >= 44, f"{width}px secondary navigation target must be at least 44px"
        assert page.locator(".theme-switcher summary").bounding_box()["height"] >= 44, f"{width}px theme control must be at least 44px"

    page.set_viewport_size({"width": 320, "height": 800})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "open gallery group must fit at 320px"
    page.set_viewport_size({"width": 1280, "height": 900})
    print("PASS: 119 originals (28 direct + 91 full), 27 groups, four topics, exact source record links and mobile fit")

    page.goto(BASE_URL + "/galerie/", wait_until="domcontentloaded")
    first_gallery_group = page.locator(".gallery-originals-group").first
    if not first_gallery_group.evaluate("element => element.open"):
        first_gallery_group.locator("summary").click()
    first_gallery_group.locator(".restored-photo > a").first.click()
    dialog = page.locator("#gallery-lightbox")
    dialog.wait_for(state="visible")
    assert dialog.locator("[data-gallery-image]").evaluate("async img => {await img.decode(); return img.naturalWidth > 0 && img.naturalHeight > 0}")
    assert "px" in dialog.locator("[data-gallery-resolution]").inner_text()
    dialog.locator("[data-gallery-zoom]").click()
    assert dialog.locator("[data-gallery-zoom]").get_attribute("aria-pressed") == "true"
    dialog.locator("[data-gallery-zoom]").click()
    assert dialog.locator("[data-gallery-zoom]").get_attribute("aria-pressed") == "false"
    dialog.locator("[data-gallery-close]").click()

    page.goto(BASE_URL + "/", wait_until="domcontentloaded")
    hero_heading = page.locator("#hero-title")
    hero_lines = hero_heading.evaluate("""element => {
      const range = document.createRange();
      const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
      const lineTops = new Set();
      while (walker.nextNode()) {
        const node = walker.currentNode;
        for (let offset = 0; offset < node.length; offset += 1) {
          range.setStart(node, offset);
          range.setEnd(node, offset + 1);
          const rect = range.getBoundingClientRect();
          if (rect.width > 0) lineTops.add(Math.round(rect.top));
        }
      }
      return lineTops.size;
    }""")
    assert hero_lines <= 2, f"desktop hero heading should fit in two lines, got {hero_lines}"
    nav = page.get_by_role("navigation", name="Hlavní navigace")
    primary_links = nav.locator(":scope > a")
    assert primary_links.count() == 6, "primary navigation must include six direct links"
    nav_targets = primary_links.evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert nav_targets == ["/prace-s-hlasem/", "/akce/", "/hudba/", "/o-mne/", "/galerie/", "/kontakt/"], f"navigation route mismatch: {nav_targets}"
    secondary = nav.locator("details.main-nav-more")
    assert secondary.count() == 1, "secondary navigation disclosure must exist once"
    assert secondary.locator("summary").inner_text().strip() == "Další"
    secondary_targets = secondary.locator("ul a").evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert secondary_targets == ["/archiv/", "/theta-healing/"], f"secondary route mismatch: {secondary_targets}"
    assert not secondary.evaluate("element => element.open"), "secondary navigation starts collapsed on a primary route"
    summary = secondary.locator("summary")
    nav.locator(":scope > a").nth(5).focus()
    page.keyboard.press("Tab")
    assert summary.evaluate("element => element === document.activeElement"), "Tab must reach the secondary disclosure"
    assert summary.evaluate("element => element.matches(':focus-visible')"), "secondary disclosure must show keyboard focus"
    page.keyboard.press("Space")
    assert secondary.evaluate("element => element.open"), "Space must open secondary navigation"
    assert page.evaluate("""() => {
      const theme = document.querySelector(".theme-switcher summary").getBoundingClientRect();
      const more = document.querySelector(".main-nav-more summary").getBoundingClientRect();
      return theme.right <= more.left || more.right <= theme.left || theme.bottom <= more.top || more.bottom <= theme.top;
    }"""), "desktop theme and navigation controls must not overlap"
    page.keyboard.press("Tab")
    assert secondary.locator("ul a").first.evaluate("element => element === document.activeElement"), "opened secondary link must follow its summary in tab order"
    assert secondary.locator("ul a").first.evaluate("element => element.matches(':focus-visible')"), "secondary links must show keyboard focus"
    assert secondary.locator("summary").bounding_box()["height"] >= 40
    assert secondary.locator("ul a").first.bounding_box()["height"] >= 40
    page.keyboard.press("Shift+Tab")
    assert summary.evaluate("element => element === document.activeElement"), "Shift+Tab must return to the summary"
    page.keyboard.press("Enter")
    assert not secondary.evaluate("element => element.open"), "Enter must close secondary navigation"
    footer_nav = page.get_by_role("navigation", name="Všechny stránky")
    footer_targets = footer_nav.locator("a").evaluate_all("(links) => links.map((link) => new URL(link.href).pathname)")
    assert set(footer_targets) == set(ROUTES[:9]), f"footer route mismatch: {footer_targets}"
    for route in secondary_targets:
        response = page.goto(BASE_URL + route, wait_until="domcontentloaded")
        assert response and response.status == 200, f"secondary route {route} must return HTTP 200"
        active_secondary = page.locator("details.main-nav-more")
        assert active_secondary.evaluate("element => element.open"), f"secondary navigation must open on {route}"
        assert active_secondary.locator(f'a[href="{route}"]').get_attribute("aria-current") == "page", f"{route} must be marked current"
    page.goto(BASE_URL + "/", wait_until="domcontentloaded")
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

    # Retain all original YouTube links, but never request remote media during
    # this check. Only the local static build is loaded; no video is played.
    media_records = {1: 4, 5: 4, 8: 3, 9: 3, 10: 0, 14: 0, 15: 1, 16: 3,
                     19: 20, 20: 13, 24: 0, 34: 5, 36: 9}
    media_page = browser.new_page(viewport={"width": 1280, "height": 900}, service_workers="block")
    try:
        from urllib.parse import urlsplit
        local_origin = urlsplit(BASE_URL)
        def local_only(route):
            target = urlsplit(route.request.url)
            if (target.scheme, target.netloc) == (local_origin.scheme, local_origin.netloc):
                route.continue_()
            else:
                route.abort()
        media_page.route("**/*", local_only)
        for record_id, expected_count in media_records.items():
            media_page.goto(BASE_URL + f"/archiv/?id={record_id}", wait_until="domcontentloaded")
            media_page.locator("#archive-article").wait_for(state="visible")
            counts = media_page.locator("#archive-article a[href]").evaluate_all("""links => {
              const video = links.map(a => new URL(a.href)).filter(url => url.hostname === 'www.youtube.com');
              return { total: video.length, https: video.filter(url => url.protocol === 'https:').length };
            }""")
            if counts != {"total": expected_count, "https": expected_count}:
                raise RuntimeError(f"record {record_id}: expected {expected_count} HTTPS YouTube links, got {counts}")
        print("PASS: 65 allowed historical YouTube references remain HTTPS; 18 links hidden in approved placeholders; no remote playback or fetch")
    finally:
        media_page.close()

    # Keep text-search regression coverage on a neutral, route-intercepted index.
    synthetic_topics = [
        {"id": f"synthetic-topic-{number}", "label": f"Synthetic topic {number}"}
        for number in range(1, 8)
    ]
    synthetic_archive_index = {
        "schemaVersion": 1,
        "recordCount": 63,
        "topics": synthetic_topics,
        "records": [
            {
                "id": index,
                "title": "Synthetic target record" if index == 0 else f"Synthetic record {index}",
                "url": f"https://example.invalid/record/{index}",
                "topicIds": [],
                "kind": "text",
            }
            for index in range(63)
        ],
    }
    synthetic_index_hits = []
    synthetic_page = browser.new_page(viewport={"width": 1280, "height": 900})
    try:
        def fulfill_synthetic_archive_index(route):
            synthetic_index_hits.append(True)
            route.fulfill(status=200, json=synthetic_archive_index)

        synthetic_page.route("**/archive-index.json", fulfill_synthetic_archive_index)
        synthetic_page.goto(BASE_URL + "/archiv/", wait_until="domcontentloaded")
        synthetic_page.wait_for_function(
            "document.querySelector('#archive-count')?.textContent === '63 původních záznamů'"
        )
        if len(synthetic_index_hits) != 1:
            raise RuntimeError("synthetic archive index fixture was not used exactly once")

        search = synthetic_page.locator("#archive-query")
        search.fill("SYNTHETIC TARGET")
        synthetic_page.wait_for_function(
            "document.querySelectorAll('#archive-results a.archive-card').length === 1"
        )
        if synthetic_page.locator("#archive-results a.archive-card").count() != 1:
            raise RuntimeError("synthetic text search must return one matching card")
        if synthetic_page.locator("#archive-results a.archive-card h2").inner_text() != "Synthetic target record":
            raise RuntimeError("synthetic text search returned the wrong card")

        search.fill("synthetic-no-match-sentinel")
        synthetic_page.wait_for_function(
            "document.querySelector('.archive-empty') !== null"
        )
        if synthetic_page.locator("#archive-results a.archive-card").count() != 0:
            raise RuntimeError("synthetic no-match search must return zero cards")
        if synthetic_page.locator(".archive-empty").inner_text() != "Nenašli jsme žádný článek s tímto názvem.":
            raise RuntimeError("synthetic no-match state must be visible")

        search.fill("")
        synthetic_page.wait_for_function(
            "document.querySelectorAll('#archive-results a.archive-card').length === 63"
        )
        if synthetic_page.locator("#archive-results a.archive-card").count() != 63:
            raise RuntimeError("clearing synthetic text search must restore all 63 cards")
    finally:
        synthetic_page.close()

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
    page.goto(BASE_URL + "/?style=original", wait_until="domcontentloaded")
    mobile_secondary = page.locator("details.main-nav-more")
    mobile_summary = mobile_secondary.locator("summary")
    mobile_summary.focus()
    page.keyboard.press("Enter")
    assert mobile_secondary.evaluate("element => element.open"), "mobile secondary navigation must open without a separate script"
    assert all(link.is_visible() for link in mobile_secondary.locator("ul a").all()), "all secondary routes must be visible when expanded"
    mobile_menu = mobile_secondary.locator("ul").bounding_box()
    assert mobile_menu and mobile_menu["x"] >= 0 and mobile_menu["x"] + mobile_menu["width"] <= 320, "expanded menu must remain within the mobile viewport"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "expanded mobile navigation must not overflow"
    assert page.evaluate("""() => {
      const theme = document.querySelector(".theme-switcher summary").getBoundingClientRect();
      const more = document.querySelector(".main-nav-more summary").getBoundingClientRect();
      return theme.right <= more.left || more.right <= theme.left || theme.bottom <= more.top || more.bottom <= theme.top;
    }"""), "theme and navigation controls must not overlap"
    no_js_page = browser.new_page(viewport={"width": 320, "height": 800}, java_script_enabled=False)
    no_js_response = no_js_page.goto(BASE_URL + "/?style=original", wait_until="domcontentloaded")
    assert no_js_response and no_js_response.status == 200, "static route must work with JavaScript disabled"
    no_js_secondary = no_js_page.locator("details.main-nav-more")
    no_js_secondary.locator("summary").press("Enter")
    assert no_js_secondary.evaluate("element => element.open"), "native secondary disclosure must work without JavaScript"
    assert no_js_secondary.locator("ul a").evaluate_all("(links) => links.map(a => a.getAttribute('href'))") == ["/archiv/", "/theta-healing/"], "both secondary destinations must remain in the no-JS document"
    assert no_js_page.get_by_role("navigation", name="Hlavní navigace").locator('a[href="/galerie/"]').count() == 1, "gallery must be directly reachable without JavaScript"
    no_js_page.close()

    assert not errors, f"browser console errors: {errors}"
    browser.close()

print(
    f"PASS: ten routes, {len(local_targets)} local links/assets, {len(fragment_targets)} deep links, "
    "headings, navigation, keyboard, noindex, three persistent themes at 320px, and no browser errors"
)
