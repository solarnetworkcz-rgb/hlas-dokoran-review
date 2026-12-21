#!/usr/bin/env python3
"""Dependency-free checks for the Pages-subpath-safe review prototype."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

PAGE = Path(__file__).resolve().parents[1] / "prototype" / "index.html"
BASE = "/hlas-dokoran-review/prototype/"


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.hrefs, self.lang = set(), [], None
        self.tags = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if tag == "html": self.lang = attrs.get("lang")
        if attrs.get("id"): self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"): self.hrefs.append(attrs["href"])


def main():
    source = PAGE.read_text(encoding="utf-8")
    p = Audit(); p.feed(source)
    errors = []
    if p.lang != "cs": errors.append("document language must be cs")
    for required in ("obsah", "uvod", "o-mne", "nabidka", "hudba", "theta", "akce", "galerie", "kontakt"):
        if required not in p.ids: errors.append(f"missing required id: {required}")
    for href in p.hrefs:
        if href.startswith("/") and not href.startswith(BASE): errors.append(f"root-relative Pages-unsafe URL: {href}")
        if href.startswith("#") and href[1:] not in p.ids: errors.append(f"broken anchor: {href}")
    if 'name="robots" content="noindex,nofollow"' not in source: errors.append("prototype must stay noindex")
    if '<link rel="icon" href="data:,">' not in source: errors.append("data favicon missing")
    if re.search(r"<form\b", source, re.I): errors.append("unexpected form in static prototype")
    scripts = re.findall(r"<script\b[^>]*>\s*</script>", source, re.I)
    if scripts != ['<script src="events.js" defer></script>']:
        errors.append("only the local deferred events.js script is allowed")
    if "hlasdokoran@seznam.cz" not in source: errors.append("contact address missing")
    if "náhradou lékařské diagnostiky či léčby" not in source: errors.append("Theta Healing health-care disclaimer missing")
    if "nemáme potvrzené fotografie" not in source: errors.append("gallery rights placeholder missing")
    if errors:
        print("FAIL"); print("\n".join(f"- {e}" for e in errors)); return 1
    print(f"PASS: {PAGE.name}: {len(p.hrefs)} links, {len(p.ids)} ids, Pages subpath, anchors, language, noindex")
    return 0


if __name__ == "__main__": sys.exit(main())
