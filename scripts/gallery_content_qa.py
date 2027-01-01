#!/usr/bin/env python3
"""Verify the real visitor journeys; no remote media requests."""
from os import environ
from playwright.sync_api import sync_playwright
base = environ.get("SITE_SMOKE_URL", "http://127.0.0.1:8766")
routes = ["/", "/o-mne/", "/prace-s-hlasem/", "/akce/", "/hudba/", "/theta-healing/", "/kontakt/", "/galerie/", "/archiv/"]
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=environ.get("CHROMIUM_PATH"), args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    ids = []
    homes = {}
    for route in routes:
        page.goto(base + route, wait_until="domcontentloaded")
        entries = page.locator("a[data-archive-primary]").evaluate_all("(a) => a.map(x => [x.dataset.archivePrimary, x.getAttribute('href')])")
        assert entries, f"missing contextual archive links on {route}"
        for identity, href in entries:
            assert href == "/archiv/?id=" + identity
            ids.append(int(identity))
            homes[int(identity)] = route
    assert sorted(ids) == list(range(63)), f"primary homes must cover 63 original records once: {ids}"
    # Privacy must be verified on the generated deployed artifact, not only in the renderer.
    public_index = page.request.get(base+"/archive-index.json").json()
    for identity in (10,14,24,32):
        row = public_index["records"][identity]
        expected_url = "urn:hlas-dokoran:redacted:"+str(identity)
        assert row["redacted"] is True and row["url"] == expected_url and row["title"] == "Historický obsah skryt do schválení"
        response = page.request.get(base+f"/archive-records/{identity}.json")
        assert response.status == 200
        assert response.json() == {"schemaVersion":1,"id":identity,"record":{"title":"Historický obsah skryt do schválení","url":expected_url,"html":"<p>Historický obsah není v tomto náhledu k dispozici.</p>","redacted":True}}
        page.goto(base+f"/archiv/?id={identity}",wait_until="domcontentloaded")
        page.get_by_text("Historický obsah není v tomto náhledu k dispozici.",exact=True).wait_for(state="visible")
        assert page.locator("#archive-article .archive-source").count() == 0
    assert page.request.get(base+"/archive-content.json").status == 404
    assert page.request.get(base+"/archive-topics.json").status == 404
    print("PASS: four exact public placeholders and absent raw master/source topics; no original link")
    # Every historical article has a deterministic way back to its own
    # thematic section. A shared image keeps links to both source records.
    for identity, route in sorted(homes.items()):
        page.goto(base + f"/archiv/?id={identity}", wait_until="domcontentloaded")
        home = page.locator("#archive-article a[data-archive-home]")
        home.wait_for(state="visible")
        assert home.count() == 1, f"exactly one primary return for {identity}"
        assert home.get_attribute("href") == route + "#archive-context-title", f"wrong primary home {identity}"
        assert page.locator("#archive-article nav[aria-label='Související části webu']").count() == 1
    page.goto(base + "/archiv/?id=46", wait_until="domcontentloaded")
    gallery_link = page.locator("#archive-article a[data-archive-gallery]")
    gallery_link.wait_for(state="visible")
    assert gallery_link.get_attribute("href") == "/galerie/#gallery-source-46-1"
    gallery_link.click()
    target = page.locator("#gallery-source-46-1")
    assert target.evaluate("d => d.open"), "a deep link opens its exact gallery group"
    assert target.locator(".restored-photo > a").first.is_visible()
    target.locator("a[href='/archiv/?id=46']").first.click()
    page.locator("#archive-article a[data-archive-home]").wait_for(state="visible")
    page.locator("#archive-article a[data-archive-home]").click()
    assert page.locator("a[data-archive-primary='46']").is_visible()
    page.goto(base + "/archiv/?id=5", wait_until="domcontentloaded")
    page.locator("#archive-article a[data-archive-home]").wait_for(state="visible")
    related = page.locator("#archive-article a[data-archive-gallery]").evaluate_all("(a) => a.map(x => x.getAttribute('href'))")
    assert "/galerie/#gallery-source-5-1" in related and any(x.startswith("/galerie/#gallery-source-10-") for x in related), "shared photo provenance must retain both destinations"
    page.goto(base + "/archiv/?id=23", wait_until="domcontentloaded")
    page.locator("#archive-article a[data-archive-home]").wait_for(state="visible")
    assert page.locator("#archive-article a[data-archive-gallery]").count() >= 1, "verified shared workshop images must remain discoverable from record 23"
    assert page.locator("#archive-article a[data-archive-gallery]").get_attribute("href").startswith("/galerie/#gallery-source-10-")
    page.goto(base + "/archiv/?id=999", wait_until="domcontentloaded")
    page.get_by_text("Tento záznam v archivu není.", exact=False).wait_for(state="visible")
    assert page.locator("#archive-article a[data-archive-home], #archive-article a[data-archive-gallery]").count() == 0
    print("PASS: all 63 exact article return links; gallery deep link opens exact group, source round trip, shared provenance, invalid record")
    page.goto(base + "/galerie/", wait_until="domcontentloaded")
    photos = page.locator(".restored-photo > a")
    assert photos.count() == 119
    photos.first.click()
    dialog = page.locator("#gallery-lightbox")
    dialog.wait_for(state="visible")
    assert dialog.locator("[data-gallery-count]").inner_text() == "1 / 119"
    assert dialog.locator("[data-gallery-original]").get_attribute("href") == photos.first.get_attribute("href")
    page.keyboard.press("ArrowRight")
    assert dialog.locator("[data-gallery-count]").inner_text() == "2 / 119"
    page.keyboard.press("End")
    assert dialog.locator("[data-gallery-count]").inner_text() == "119 / 119"
    dialog.locator("[data-gallery-next]").click()
    assert dialog.locator("[data-gallery-count]").inner_text() == "1 / 119"
    page.keyboard.press("Escape")
    assert not dialog.is_visible()
    assert photos.first.evaluate("a => document.activeElement === a")
    # The small historical source is deliberately not the featured photo.
    low = page.locator('.restored-photo > a[href="/assets/5d3ab7a274bda132f0e960bc53d3a167e2a88874acd1a3dc255318abb321d004.jpg"]')
    group = low.locator("xpath=ancestor::details")
    if not group.evaluate("d => d.open"):
        group.locator("summary").click()
    low.click()
    assert dialog.locator("[data-gallery-image]").evaluate("async img => {await img.decode(); return img.getBoundingClientRect().height > img.naturalHeight && img.getBoundingClientRect().height > 400}")
    assert "menší původní snímek" in dialog.locator("[data-gallery-resolution]").inner_text()
    assert dialog.locator("[data-gallery-source]").get_attribute("href") in ["/archiv/?id=14", base + "/archiv/?id=14"]
    dialog.locator("[data-gallery-close]").click()
    page.set_viewport_size({"width": 320, "height": 800})
    photos.first.click()
    assert dialog.is_visible()
    assert dialog.evaluate("d => d.getBoundingClientRect().width <= innerWidth")
    dialog.locator("[data-gallery-next]").click()
    assert dialog.locator("[data-gallery-count]").inner_text() == "2 / 119"
    dialog.locator("[data-gallery-close]").click()
    assert not dialog.is_visible()
    browser.close()
print("PASS: 63 unique contextual homes, 119 gallery originals, dialog navigation, wrap, focus restoration and mobile")
