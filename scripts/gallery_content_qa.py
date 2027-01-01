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
    for route in routes:
        page.goto(base + route, wait_until="domcontentloaded")
        entries = page.locator("a[data-archive-primary]").evaluate_all("(a) => a.map(x => [x.dataset.archivePrimary, x.getAttribute('href')])")
        assert entries, f"missing contextual archive links on {route}"
        for identity, href in entries:
            assert href == "/archiv/?id=" + identity
            ids.append(int(identity))
    assert sorted(ids) == list(range(63)), f"primary homes must cover 63 original records once: {ids}"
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
