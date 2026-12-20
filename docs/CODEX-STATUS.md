# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 2026-07-14 (cloud task)

## Provenance a přístupy

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`, větev `feat/mon-akirah-public-site-prototype-20261220`, HEAD `b277b3a3b2baf05d43b3b05f2e4a56f8d7c17c2a`.
- GitHub HTTPS read ověřen přes `git ls-remote`; write/PR oprávnění nebylo ověřeno.
- V tomto běhovém prostředí nejsou k dispozici specializované konektory pro Vercel, Figma, Canva, Firecrawl, OpenSEO ani Drive. Stav: `ACCESS_REQUIRED` pro případnou práci s těmito službami; žádné přihlášení či nasazení nebylo provedeno.
- Načteno issue handoff z feature větve a inventura z `docs/mon-akirah-restart-20261220`; aplikace je zatím jen statický HTML prototyp v `prototype/`. Nenalezen jiný checkout kanonické aplikace.
- PR #3 existuje (`refs/pull/3/head` = feature HEAD), jeho webové detaily ani issue #4 nebyly přes GitHub API dostupné. Neověřené.

## Ověření

- `python3 scripts/check_prototype.py`: `PASS` — 21 odkazů, 15 ID, Pages subpath, kotvy, jazyk a noindex.
- Playwright lokálně přes HTTP: `PASS` spuštěním serveru `python3 -m http.server 8765 --bind 127.0.0.1` a `python3 scripts/playwright_smoke.py` — 200 na `/prototype/`, přítomné main/title/navigace, skip link dosažitelný klávesnicí, bez horizontálního přetoku při šířkách 1280 a 390 px. Test vyžaduje Python Playwright a Chromium; lze nastavit cestu přes `CHROMIUM_PATH`.
- Build není relevantní (samostatný HTML soubor bez build systému). Lighthouse, CI a Vercel preview: `NOT RUN`.
- Produkční Blogger, DNS a hlavní větev nebyly upraveny.

## Blokátory a další kroky

1. Potřebujeme autorizovaný read/write GitHub pro kontrolu issue/PR a zveřejnění změn v draft PR.
2. Figma read přístup nebo export návrhu pro vizuální implementaci; schválené texty/fotografie a práva k nim.
3. Vercel přístup k izolovanému preview projektu, s potvrzením nulových nákladů.
4. Než se z prototypu stane samostatná aplikace, potvrdit, že kanonický zdroj není jinde; dostupné stopy nyní ukazují pouze tento statický prototyp.

Žádné současné termíny, ceny, citace ani zdravotní tvrzení nebyly doplněny. Kontaktní proces zůstává e-mailový a záloha až po potvrzení místa.
