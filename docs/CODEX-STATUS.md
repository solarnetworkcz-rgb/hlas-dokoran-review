# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 2026-12-20 (Codex Cloud read-only access diagnostics)

## Provenance a přístupy

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`, větev `feat/mon-akirah-public-site-prototype-20261220`.
- GitHub: Codex nástroj není samostatný GitHub MCP server, ale `gh` je přihlášen jako `solarnetworkcz-rgb` přes platformní `GH_TOKEN`; `gh api user`, repo, Issue #4, PR #3 a read-only `git ls-remote` prošly. Repo API na správném repozitáři hlásí `pull=true`, `push=true`, `admin=true`. Do zápisu nebylo v rámci diagnostiky zasahováno.
- Figma: v Codexu není Figma MCP nástroj. Uživatelův Figma file key `YPgHmFKL05GnnBsjYrYAH7` byl testován přes `www.figma.com/design/...` i `api.figma.com/v1/files/...`; oba požadavky skončily `Tunnel connection failed: 403 Forbidden` ještě na síťovém proxy. Cloud desktop capability je hlášena enabled, ale sdílený browser runtime v tomto tasku vrací `Browser runtime unavailable`. Autentizace a oprávnění k Figma souboru proto nelze ověřit.
- Vercel: v Codexu není Vercel MCP nástroj, v kontejneru není `vercel` CLI ani `VERCEL_*` binding. `environment_status` ukazuje prázdné secret/runtime variable bindings. Síť do `api.vercel.com` funguje, ale read-only `GET /v9/projects` vrací HTTP 403 s JSON `missing authentication token`; proto nelze přečíst projekty ani ověřit právo k bezpečnému preview projektu. V repozitáři není `.vercel/project.json` ani `vercel.json`. Nic nebylo nasazeno.
- Načteno issue handoff z feature větve a inventura z `docs/mon-akirah-restart-20261220`; aplikace je zatím jen statický HTML prototyp v `prototype/`. Nenalezen jiný checkout kanonické aplikace.
- PR #3 je otevřený draft, base `main`; zůstává bez merge. Commit `a9933dffb80a0beefbaef8a11edc0d742e8c2dce` byl přesný checkout/remote HEAD při testu Playwright.
- Aktuální HEAD PR po diagnostickém commitu: `e176a302ded260a485bc5cc761c4a97e9e158d86`. CI na tomto dokumentačním commitu prošlo.

## Ověření

- `python3 scripts/check_prototype.py`: `PASS` — 24 odkazů, 19 ID, Pages subpath, kotvy, jazyk, noindex, data favicon a obsahové disclaimery Theta/Galerie.
- Playwright lokálně přes HTTP: `PASS` spuštěním serveru `python3 -m http.server 8765 --bind 127.0.0.1` a `python3 scripts/playwright_smoke.py` — 200 na `/prototype/`, přítomné main/title/navigace, skip link dosažitelný klávesnicí, bez horizontálního přetoku při šířkách 1280 a 390 px. Test vyžaduje Python Playwright a Chromium; lze nastavit cestu přes `CHROMIUM_PATH`.
- Ověřeno na přesném checkoutu a remote HEAD `a9933dffb80a0beefbaef8a11edc0d742e8c2dce`; stávající kalendář i testy jsou přítomné.
- GitHub Actions `Prototype smoke checks`: `PASS`, run 50605926707 (PR #3), Chromium instalace + statická a browser kontrola.
- Starý CircleCI status: `FAIL` — “No configuration was found in your project”. Tento repozitář používá branch-based Pages a nemá CircleCI config; nový GitHub Actions check prošel.
- Blogger feed: `PASS` — Pages Atom feed nahlásil 62 stránek (7 read-only požadavků) a Posts feed 1 příspěvek. GET kontrola všech 63 inventarizovaných URL vrátila HTTP 200. Všechny položky jsou v `docs/MIGRATION-URL-INVENTORY.csv` a obsah zůstává nezkontrolovaný. Sitemap obsahovala pouze jednu URL. Média nejsou pokryta.
- Build není relevantní (samostatný HTML soubor bez build systému). Vercel preview: `NOT RUN`.
- Prototyp doplněn o přímé navigační cíle Theta Healing a Galerie. Theta sekce uvádí, že nejde o zdravotní péči; galerie otevřeně uvádí chybějící potvrzená média/práva. Fotografie ani smyšlené záběry přidány nebyly.
- Kalendář nyní čte editovatelný `prototype/content/events.json` podle schématu. Prohlížeč zobrazí jen validně strukturované publikované události, budoucí odděluje od archivu, drafty/zrušené skryje a detaily povolí jen přes HTTPS. JSON je zatím prázdný; Playwright simuluje future, past, draft, cancelled i nebezpečné HTML/URL případy.
- Lighthouse lokálně nad `/prototype/` po přidání event skriptu: Performance 100, Accessibility 100, Best Practices 100, SEO 60. SEO audit `is-crawlable` záměrně selhává kvůli `noindex,nofollow` na nedokončeném prototypu. Chyba 404 pro favicon byla opravena data faviconem; browser smoke ověřuje, že nevznikají console/page errors.
- Produkční Blogger, DNS a hlavní větev nebyly upraveny.

## Blokátory a další kroky

1. GitHub zápis funguje; změny jsou v draft PR #3. Automatický merge neproběhl.
2. Figma read přístup nebo export návrhu pro vizuální implementaci; schválené texty/fotografie a práva k nim.
3. Vercel přístup k izolovanému preview projektu, s potvrzením nulových nákladů.
4. Než se z prototypu stane samostatná aplikace, potvrdit, že kanonický zdroj není jinde; dostupné stopy nyní ukazují pouze tento statický prototyp.

Žádné současné termíny, ceny, citace ani zdravotní tvrzení nebyly doplněny. Kontaktní proces zůstává e-mailový a záloha až po potvrzení místa.

## Cloud onboarding konfigurace

Draft konfigurace byl uložen pro oba checkouty s přesnými SHA, reprodukovatelným install skriptem (Playwright 1.62.0 + Chromium v `/tmp`) a start instrukcemi. Draft vyžaduje publikaci přes environment settings; uložením nebyl nový runtime ani další task změněn. Po každé změně zdrojové větve je potřeba repozitářový pin v draftu aktualizovat.
