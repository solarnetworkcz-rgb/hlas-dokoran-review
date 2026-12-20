# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 20. 12. 2026, 16:59 UTC

## Stav projektu

- Repo: solarnetworkcz-rgb/hlas-dokoran-review; větev feat/mon-akirah-public-site-prototype-20261220.
- Ověřený zdrojový HEAD při této kvalifikaci: b6dcbf5140fc761a06a9bbd30762e8e22aad8148. Větev odpovídala originu a pracovní strom byl před tímto zápisem čistý.
- Draft PR #3 zůstává otevřený proti main, neproběhlo sloučení.
- Aplikace je v site/ jako Astro + TypeScript. Původní prezentace v kořeni a Blogger zůstávají nedotčeny.
- Obsah je zatím ručně editovatelný v Git; externí CMS ani serverová přihláška nejsou součástí tohoto MVP.

## Ověření na HEAD b6dcbf5

- Node v24.22.3 a npm 11.19.1; npm ci z lockfile: PASS, nainstalováno 270 balíčků, žádná změna tracked souborů.
- npm run check: PASS, 0 chyb, 0 varování, 0 hints.
- npm test: PASS, 3/3 testů.
- npm run build: PASS, 9 statických rout.
- python3 scripts/check_prototype.py: PASS, 24 odkazů a obsahové guardy.
- python3 scripts/check_events.py: PASS, prázdný aktuální katalog, shoda schématu a 6 validačních fixtures.
- python3 scripts/playwright_smoke.py: PASS na desktopu i mobilu.
- python3 scripts/site_smoke.py: PASS pro všech 9 rout, interní odkazy, navigaci, klávesnici, noindex a desktop/mobile bez overflow či chyb konzole.
- python3 scripts/site_a11y.py: PASS, axe-core WCAG 2.1 A/AA, 9 rout, 0 porušení.
- git diff --check: PASS před tímto zápisem.
- GitHub Actions run 50640626955, událost push, workflow Prototype smoke checks: PASS na témže SHA.

## Preview a CI

- Vercel projekt hlas-dokoran-preview, chráněný týmovou SSO, bez vlastní domény.
- Deployment dpl_2ASuKAPyaXmFQCDcz1qRQuj6pm7e je READY; Vercel API potvrzuje feature větev a SHA b6dcbf5140fc761a06a9bbd30762e8e22aad8148.
- Feature alias: https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app
- V této kvalifikaci nebylo použito dočasné bypass oprávnění k chráněnému preview. Stav READY a exact source SHA byly ověřeny přes Vercel API; live HTTP status nebyl znovu načítán.
- GitHub Actions je pro tuto feature větev skutečně spuštěn a úspěšný. Starý status CircleCI je ERROR, protože repozitář nemá CircleCI konfiguraci; nejde o běh produktu.
- Vercel automatické deploymenty z main zůstávají zakázány v site/vercel.json. Žádné produkční cílení, doména, DNS ani Blogger nebyly změněny.

## Obsah a bezpečné hranice

- Osm obsahových rout: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt; plus 404.
- Akce čtou jediný zdroj prototype/content/events.json. Katalog nemá ověřené aktuální záznamy; návrhy a zrušené akce se nezobrazují.
- Fotografie a záznamy čekají na souhlasy a licence. E-mail a texty čekají na potvrzení provozovatelkou. Theta Healing je výslovně odlišen od zdravotní péče.
- noindex,nofollow zůstává aktivní. Není aktivní nový formulář, automatická platba ani veřejné produkční publikování.

## Zbývající blokátory

1. Provozovatelka musí potvrdit texty, kontaktní adresu, nabídky, odkazy a budoucí termíny a poskytnout pouze schválená média.
2. Dokumentace lokální policy stále popisuje publikaci přes GitHub Pages a GitHub Actions jako nepotřebné, ale feature větev obsahuje skutečný Actions workflow a používá Vercel pro chráněné preview. Tento rozdíl vyžaduje rozhodnutí vlastníka před změnou publikační cesty; v tomto běhu nebyl tiše přepsán.
3. npm audit --omit=optional hlásí 4 střední nálezy přes css-what, css-select a svgo v závislostech Astro. Automatická oprava navrhuje downgrade Astro na 5.15.9; nebyla použita, protože jde o breaking změnu a kompatibilita nebyla prokázána.
4. Inventura původních URL je návrhová. Úplná migrace obsahu, schválení 301 mapy, veřejný SEO audit a cílový HTTP smoke jsou až přejímací práce; DNS ani původní web se nesmí měnit.

## Přejímací stav

MVP je lokálně sestavitelné a kvalifikované na uvedeném SHA. Návrh feature preview je READY. Web není obsahově převzatý ani uvolněný do produkce. PR #3 zůstává draft a SECURITY_HOLD/RELEASE_HOLD zůstávají v platnosti.
