# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 20. 12. 2026, 18:52 UTC

## Stav projektu

- Repo: solarnetworkcz-rgb/hlas-dokoran-review; větev feat/mon-akirah-public-site-prototype-20261220.
- Ověřený aplikační commit pro tuto kvalifikaci: 23d52fd32294eba80ec9f04fa01ce8ba1f292853. Je to přesný zdrojový commit s připnutým CSS parser override a regresním testem.
- Draft PR #3 zůstává otevřený proti main, neproběhlo sloučení.
- Aplikace je v site/ jako Astro + TypeScript. Původní prezentace v kořeni a Blogger zůstávají nedotčeny.
- Obsah je zatím ručně editovatelný v Git; externí CMS ani serverová přihláška nejsou součástí tohoto MVP.

## Ověření na aplikačním commitu 23d52fd

- Node v24.22.3 a npm 11.19.1; npm ci z lockfile: PASS, nainstalováno 270 balíčků, žádná změna tracked souborů.
- npm run check: PASS, 0 chyb, 0 varování, 0 hints.
- npm test: PASS, 4/4 testů včetně testu kompatibility SVGO/CSS selektorů.
- npm run build: PASS, 9 statických rout.
- npm audit --omit=optional: PASS, 0 zranitelností; css-what je přesný override 8.1.0.
- python3 scripts/check_prototype.py: PASS, 24 odkazů a obsahové guardy.
- python3 scripts/check_events.py: PASS, prázdný aktuální katalog, shoda schématu a 6 validačních fixtures.
- python3 scripts/playwright_smoke.py: PASS na desktopu i mobilu.
- python3 scripts/site_smoke.py: PASS pro všech 9 rout, interní odkazy, navigaci, klávesnici, noindex a desktop/mobile bez overflow či chyb konzole.
- python3 scripts/site_a11y.py: PASS, axe-core WCAG 2.1 A/AA, 9 rout, 0 porušení.
- git diff --check: PASS před tímto zápisem.
- Přesný post-push GitHub Actions/Vercel výsledek tohoto aplikačního commitu bude zaznamenán do issue #4 po doběhnutí automatických kontrol.

## Preview a CI

- Vercel projekt hlas-dokoran-preview, chráněný týmovou SSO, bez vlastní domény.
- Předchozí deployment dpl_2ASuKAPyaXmFQCDcz1qRQuj6pm7e byl READY pro commit b6dcbf5140fc761a06a9bbd30762e8e22aad8148. Nový deployment po CSS parser opravě se ověří po pushi a zapíše do issue #4.
- Feature alias: https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app
- U předchozího deploymentu nebylo použito dočasné bypass oprávnění k chráněnému preview. READY a exact source SHA byly ověřeny přes Vercel API; live HTTP status nebyl znovu načítán.
- Předchozí GitHub Actions run 50653892763 na SHA 4077bc0 byl úspěšný. Výsledek nové post-push kontroly bude doplněn do issue #4. Starý status CircleCI je ERROR, protože repozitář nemá CircleCI konfiguraci; nejde o běh produktu.
- Vercel automatické deploymenty z main zůstávají zakázány v site/vercel.json. Žádné produkční cílení, doména, DNS ani Blogger nebyly změněny.

## Obsah a bezpečné hranice

- Osm obsahových rout: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt; plus 404.
- Akce čtou jediný zdroj prototype/content/events.json. Katalog nemá ověřené aktuální záznamy; návrhy a zrušené akce se nezobrazují.
- Fotografie a záznamy čekají na souhlasy a licence. E-mail a texty čekají na potvrzení provozovatelkou. Theta Healing je výslovně odlišen od zdravotní péče.
- noindex,nofollow zůstává aktivní. Není aktivní nový formulář, automatická platba ani veřejné produkční publikování.

## Zbývající blokátory

1. Provozovatelka musí potvrdit texty, kontaktní adresu, nabídky, odkazy a budoucí termíny a poskytnout pouze schválená média.
2. Dokumentace lokální policy stále popisuje publikaci přes GitHub Pages a GitHub Actions jako nepotřebné, ale feature větev obsahuje skutečný Actions workflow a používá Vercel pro chráněné preview. Tento rozdíl vyžaduje rozhodnutí vlastníka před změnou publikační cesty; v tomto běhu nebyl tiše přepsán.
3. Auditová oprava připíná css-what 8.1.0 a má regresní test SVGO CSS selectorů. Audit na aplikačním commitu hlásí 0 zranitelností. Override překračuje transitive rozsah css-select 6; při aktualizaci Astro/SVGO se musí znovu ověřit testy i audit.
4. Inventura původních URL je návrhová. Úplná migrace obsahu, schválení 301 mapy, veřejný SEO audit a cílový HTTP smoke jsou až přejímací práce; DNS ani původní web se nesmí měnit.

## Přejímací stav

MVP je lokálně sestavitelné a kvalifikované na uvedeném aplikačním SHA. Stav nového feature preview se ověří po automatickém post-push deploymentu. Web není obsahově převzatý ani uvolněný do produkce. PR #3 zůstává draft a SECURITY_HOLD/RELEASE_HOLD zůstávají v platnosti.

## Přesný follow-up route smoke — 20. 12. 2026, 18:21 UTC

- Zdrojový testovací commit: `aaa75511c57d54faf9dfd28e6c048705f9940bce`; tree `21f10c68cb295ed1009f8e31102ececc46b3892c`.
- Zjištěná mezera: předchozí browser smoke testoval HTTP cíle interních odkazů pouze z úvodní stránky. Odkazy a lokální assety z podstránek se tak mohly vyhnout kontrole.
- Oprava: `scripts/site_smoke.py` nyní sbírá lokální `href`, `src` a `poster` ze všech devíti rout, ověřuje HTTP 200 a kontroluje existenci fragmentů interních deep linků.
- Na přesném zdrojovém tree proběhlo `npm ci`, `npm run check` (0 chyb/varování/hints), `npm test` (4/4), `npm run build` (9 rout), `npm audit --omit=optional` (0 zranitelností), `python3 scripts/check_prototype.py`, `python3 scripts/check_events.py`, `python3 scripts/site_smoke.py` a `python3 scripts/site_a11y.py`.
- Browser smoke prošel na desktopu i mobilu: všech 9 rout, 9 různých lokálních cest/assetů, 0 deep-link fragmentů aktuálně v obsahu a žádná chyba konzole. axe-core WCAG 2.1 A/AA: 9 rout, 0 porušení.
- Lokální katalog událostí zůstává prázdný. Tento výsledek nepřijímá texty, kontakt, média ani budoucí termíny a nepovoluje produkční publikaci.

## Fragmentová regrese a aktuální strom — 20. 12. 2026, 18:50 UTC

- Aktuální výchozí strom před změnou testu byl `54c147a7388dad8bfc69ac7cf602956a9bb56d34`; zahrnoval souběžnou úpravu domovské stránky podle Figmy. Testovací oprava je commit `e7524f7fdd68aabcba37d15cc7c4ba7425845bb7`, tree `6456ba4aca8cfc7b4fbeca382fe080fb082400c5`.
- Detection gap: původní výběr kontroloval jen odkazy začínající `/`. Fragmentové odkazy jako `href="#main"` a relativní odkazy se do coverage nedostaly, takže dřívější údaj o nule fragmentů nebyl důkazem jejich absence.
- Oprava: `scripts/site_smoke.py` nyní normalizuje všechny lokální `href`, `src` a `poster` přes `URL`, sbírá všechny interní `<a href>`, testuje každý fragment z nové navigace a poté znovu načte úvodní stránku pro klávesnicový test.
- Přesný source tree `e7524f7`: `npm ci` (270 balíčků), `npm run check` (0 chyb/varování/hints), `npm test` (4/4), `npm run build` (9 rout), `npm audit --omit=optional` (0 zranitelností), `python3 scripts/check_prototype.py`, `python3 scripts/check_events.py`, `python3 scripts/playwright_smoke.py`, `python3 scripts/site_smoke.py`, `python3 scripts/site_a11y.py` a `git diff --check`: PASS.
- Built-site browser smoke: 9 rout, 10 unikátních lokálních cest/assetů a 9 deep-link fragmentů; všechny cíle HTTP 200, bez chyb konzole a bez desktop/mobile overflow. axe-core WCAG 2.1 A/AA: 9 rout, 0 porušení. Prototypový browser smoke: PASS na desktopu i mobilu.
- GitHub Actions push run `50665515627` a pull-request run `50665518979`: oba SUCCESS na `e7524f7`; všechny build a oba browser kroky proběhly. Vercel deployment `dpl_Cn6WfKn5UpfTBiyyL4pDo39jMbYT` je READY pro tentýž SHA. Preview je SSO chráněné; live HTTP smoke ani bypass nebyly použity.
- Při lokálním ověření Playwright nejprve správně selhal kvůli chybějícímu Chromium; po instalaci browser runtime smoke odhalil vlastní testovací chybu při navigaci na hash stejné stránky. Harness nyní před každým deep linkem otevře jinou routu, ověří HTTP odpověď a po fragmentové smyčce znovu nastaví úvodní stránku. Nový smoke PASS pokrývá původní mezeru.
- Obsahová a publikační přejímka zůstává beze změny. Bez merge/produkčního deploye; `noindex,nofollow`, SECURITY_HOLD a RELEASE_HOLD trvají.
