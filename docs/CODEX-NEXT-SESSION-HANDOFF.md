# Předání pro další Codex — Mon Akirah / Hlas Dokořán

Stav k 20. 12. 2026 UTC. Před pokračováním si přečti také `AGENTS.md`, `DEVELOPMENT_LESSONS.md`, `VYVOJ_POLICY.json`, `docs/CODEX-HANDOFF.md` a navazující draft PR #3. Toto předání doplňuje původní zadání; nenahrazuje ho.

## Projekt a Git stav

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`.
- Pracovní větev: `feat/mon-akirah-public-site-prototype-20261220`.
- HEAD při sepsání: `1845d32dd0574fd6a5ee471332081170f20c0b7a`.
- PR #3 je existující otevřený **draft** proti `main`. Pokračuj v něm; nezakládej další PR, nemergeuj a nepushuj na `main`.
- Uživatel konkrétně požádal o ověření `a9933dfb80a0beefbaef8a11edc0d742e8c2dce`. Ten byl skutečný checkout i remote HEAD při Playwright testu. Pozdější commity přidaly hlavně přístupovou diagnostiku a validátor event fixtures; CI na HEAD `1845d32` prošlo.
- Větev byla při kontrole čistá. GitHub API potvrdilo správný repo, Issue #4 a PR #3. Účet `solarnetworkcz-rgb` má na repozitáři read/write/admin. Nepřebírej credentials; platformní GitHub auth je dostupná přes CLI.

## Co je implementované

- `prototype/index.html`: samostatný statický responzivní landing-page prototyp s navigací O mně / práce s hlasem / hudba / Theta Healing / akce / Galerie / kontakt.
- Theta sekce výslovně neprezentuje nabídku jako zdravotní péči. Galerie nemá vložené fotografie, dokud nebudou potvrzené licence a souhlasy; odkazuje na původní veřejnou galerii.
- `prototype/content/events.json` + `events.schema.json` + `events.js`: editovatelný kalendář bez backendu. Soubor je zatím prázdný, žádné současné termíny nebyly vymyšleny. Veřejně se zobrazí jen validně strukturované publikované události; draft/zrušené zůstávají skryté, minulé jdou do archivu. `Europe/Prague`, ISO datum s offsetem, detail URL pouze HTTPS.
- `docs/MIGRATION-URL-INVENTORY.csv` a `.md`: 62 Blogger pages + 1 post z public feedu. Všech 63 URL v read-only GET vrátilo 200. Cíle jsou předběžné, všechny položky zůstávají nezkontrolované; žádná přesměrování se neprováděla. Média a jejich práva nejsou inventarizovaná.
- `scripts/check_prototype.py`, `scripts/check_events.py`, `scripts/playwright_smoke.py`, `.github/workflows/prototype-smoke.yml`: statické, obsahové a browser kontroly.
- `docs/CODEX-STATUS.md`: dosavadní evidence a diagnostika služeb.

## Ověřené testy

Na přesném commitu `a9933df...` prošlo:

- `python3 scripts/check_prototype.py` — PASS (24 odkazů, 19 ID, Pages subpath, anchors, jazyk, noindex a obsahové guardy).
- `python3 scripts/check_events.py` — PASS (aktuální 0 záznamů, schema parity a validní/nevalidní test fixtures).
- Playwright Chromium smoke přes lokální HTTP — PASS (HTTP 200, navigace, skip link, šířky 1280/390 px, archiv, filtrování draft/cancelled, HTML a URL safety).
- Lighthouse nad `/prototype/` — Performance 100, Accessibility 100, Best Practices 100, SEO 60. SEO `is-crawlable` záměrně není PASS, protože nehotový prototyp má `noindex,nofollow`.

GitHub Actions `Prototype smoke checks` na HEAD `1845d32` doběhly success. Pokyny k reprodukci jsou v onboarding `start_skill` i v `prototype/README.md`.

## Diagnostika konektorů v aktuálním Codexu

| Služba | Výsledek | Co to znamená |
|---|---|---|
| GitHub | CLI/API a Git read/write fungují; oprávnění API potvrzena | Není vystaven samostatný GitHub MCP; platformní `GH_TOKEN` funguje. |
| Figma | `www.figma.com/design/...` i `api.figma.com/v1/files/...` skončily `Tunnel connection failed: 403 Forbidden` | Proxy blokuje síťové spojení dřív, než lze ověřit OAuth / file permission. V tomto Codex tasku není Figma MCP. |
| Vercel | `api.vercel.com` dosažitelné, `GET /v9/projects` odpovídá 403 `missing authentication token` | Síť funguje, ale není Vercel auth. Chybí `vercel` CLI, Vercel bindings i `.vercel/project.json` / `vercel.json`; správný projekt a preview permission nejsou ověřené. |
| Cloud browser | `Browser runtime unavailable` | Desktop capability status je enabled/unknown, ale sdílený browser runtime nejde použít. |

Přítomnost pluginů v ChatGPT mimo tento Codex task nelze z kontejneru zjistit. V aktuálně vystavených Codex MCP/tools nejsou Figma ani Vercel.

## Onboarding prostředí

Cloud onboarding draft revize 4 obsahuje oba repozitáře, Playwright 1.62.0 instalovaný do `/tmp` venv a Chromium v `/tmp/hlas-playwright-browsers`, plus start instrukce. Draft vyžaduje publikaci v environment settings; samotné uložení neaplikovalo runtime změny.

Po publish ověř v novém/runtime tasku, že `environment_status` odpovídá očekávanému published version a workspace obsahuje commit. Při dalším commitu aktualizuj `config.repositories` pin na skutečný HEAD.

## Další kroky a hranice

1. Uživatel musí autorizovat Figma read-only přístup k file key `YPgHmFKL05GnnBsjYrYAH7` nebo poskytnout oprávněný export. Bez toho nelze vizuálně sladit s návrhem.
2. Uživatel musí připojit Vercel a potvrdit správný staging/preview projekt s oprávněním vytvořit preview bez produkčního aliasu a bez placených funkcí. Nežádej token v chatu.
3. Po získání přístupů přečti Figmu a Vercel projekt pouze read-first; ověř team/project identity před jakýmkoliv preview deployem.
4. Vlastník musí schválit texty, aktuální kontaktní e-mail a práva k médiím. Bez potvrzených událostí nech JSON prázdný.
5. Připrav URL redirect návrh až po ruční kontrole zdrojových stránek; nikdy neměň Blogger ani DNS.
6. Nech `noindex` do přejímky; neupravuj rootovou prezentaci Studio 2.1.0, neslučuj PR a nenasazuj produkci.
