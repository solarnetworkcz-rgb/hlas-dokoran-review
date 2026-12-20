# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 20. 12. 2026, 18:58 UTC

## Zdroj, Figma a PR

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`, feature větev `feat/mon-akirah-public-site-prototype-20261220`.
- Ověřený HEAD při této aktualizaci: `e7ba8e06f2552bfce200f92877fa0cc70c39860d` (`docs: refresh Hlas Dokořán handoff evidence`). Aplikační commit: `54c147a7388dad8bfc69ac7cf602956a9bb56d34` (`feat: align homepage with Figma concept`). Commit testovacího harnessu `e7524f7fdd68aabcba37d15cc7c4ba7425845bb7` rozšířil kontrolu na relativní odkazy a fragmenty.
- PR #3 je otevřený draft proti `main`; není sloučený. Původní `prototype/`, rootová prezentace, `main`, Blogger ani DNS se neměnily.
- Figma soubor `YPgHmFKL05GnnBsjYrYAH7`, rám `1:2`, byl přes konektor dostupný ke čtení. Úvod nyní používá barvy, typografický směr a tři skupiny nabídek z návrhu; byl odstraněn dekorativní kruhový motiv, který ve Figmě není. Rám neposkytuje žádné statické obrázky/SVG k přenosu.
- Referenční výstup Figma MCP používal pevné výšky kratší než dvouřádkový nadpis a perex; v přiloženém screenshotu se proto překrývaly. Implementace nechává obsah přirozeně vysoký a text čitelný. Figma soubor nebyl upraven; technická zpětná vazba na tento výstup byla odeslána Figma MCP.
- Search GitHubu pro `Hlas Dokořán Studio` a `Mon Akirah` nenašel další repozitář. Tato feature větev obsahuje jedinou nalezenou Astro aplikaci.

## Ověření aplikace a testů na commitu `54c147a`

- `npm ci`: PASS, 270 balíčků z lockfile.
- `npm run check`: PASS, 0 chyb, 0 varování, 0 hints.
- `npm test`: PASS, 4/4 testů včetně kompatibility SVGO/CSS selektorů.
- `npm run build`: PASS, 9 statických rout.
- `npm audit --omit=optional`: PASS, 0 zranitelností; zachovaný override `css-what@8.1.0`.
- `python3 scripts/check_prototype.py`: PASS, 24 odkazů, 19 ID, Pages subpath, anchors, jazyk a noindex.
- `python3 scripts/check_events.py`: PASS, 0 záznamů, shoda schématu a 6 fixtures.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py` na testovacím commitu `e7524f7`: PASS, 9 rout, 10 lokálních cest/assetů, 9 fragmentových deep linků, navigace, klávesnice, Figma skupiny nabídek, noindex a desktop/mobile bez overflow či chyb konzole.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`: PASS, axe-core WCAG 2.1 A/AA, 9 rout, 0 porušení.
- `git diff --check`: PASS.
- Playwright v tomto Cloud prostředí hledal chybějící vlastní headless bundle; testy prošly s dostupným systémovým Chromium `/usr/bin/chromium`, bez instalace dalšího prohlížeče.
- GitHub Actions `Prototype smoke checks`: run `50664997573` (push) i `50665001817` (pull request) skončily SUCCESS na `54c147a`. Po rozšíření browser smoke testu skončily SUCCESS i runy `50665515627` (push) a `50665518979` (pull request) na `e7524f7`.
- Po dokumentačním commitu `e7ba8e0` skončily na aktuálním HEAD SUCCESS i GitHub Actions runy `50665962267` (push) a `50665967160` (pull request).
- Status `CircleCI Pipeline` je ERROR, protože repozitář nemá CircleCI konfiguraci; není to selhání produktového testu.

## Browser-smoke coverage

- Dřívější scanner vybíral jen cesty začínající `/`, takže vynechal relativní odkazy i `href="#main"`. Údaj o nule fragmentů nebyl důkazem, že stránka žádné nemá.
- Commit `e7524f7fdd68aabcba37d15cc7c4ba7425845bb7` rozšířil test o normalizaci lokálních URL, relativní odkazy a test všech fragmentů z nové navigace. Zachovává i následný keyboard smoke z úvodu.
- Přesný testovací strom `e7524f7` ověřil 10 různých lokálních cest/assetů a 9 fragmentových deep linků; všechny cíle vrátily HTTP 200 bez chyb konzole a bez desktop/mobile overflow.

## Vercel preview

- Projekt `hlas-dokoran-preview`, ID `prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, běží mimo produkční target.
- Přímá URL deploymentu `54c147a`: `https://hlas-dokoran-preview-i3cagxxvo-solarnetworkcz-4760.vercel.app`. Následující testovací commit `e7524f7` má READY deployment `dpl_Cn6WfKn5UpfTBiyyL4pDo39jMbYT` na `https://hlas-dokoran-preview-d6a5ycg9v-solarnetworkcz-4760.vercel.app`.
- Aktuální HEAD `e7ba8e0` má READY deployment `dpl_GbecAL1uDjBgz5QoU9gZRZ2AYxWm` na `https://hlas-dokoran-preview-jv3giqz2l-solarnetworkcz-4760.vercel.app`; Vercel metadatům odpovídá přesný SHA a feature větev.
- Feature alias: `https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app`.
- Autentizovaný Vercel HTTP smoke nad deploymentem `e7524f7` vrátil HTTP 200 na všech osmi obsahových routách i `/404.html`; všech devět odpovědí zachovalo meta `noindex,nofollow` a response header `x-robots-tag: noindex`. Úvod vrací všechny tři skupiny nabídek z Figmy.
- Autentizovaný HTTP smoke nad aktuálním deploymentem `e7ba8e0` znovu ověřil všech 9 rout: HTTP 200, správné titulky, meta `noindex,nofollow` a response header `x-robots-tag: noindex`.
- Vercel SSO ochrana zůstává zapnutá. Není vlastní doména ani produkční alias pro nový web. Automatické deploymenty z `main` jsou vypnuté v `site/vercel.json`.
- Historický neúspěšný deployment z `main` a jeho chybný alias zůstaly beze změny; funkční feature preview je od něj oddělené.

## Obsah a přejímka

- Osm obsahových rout: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt; plus 404.
- Akce čtou jediný zdroj `prototype/content/events.json`. Aktuální ověřený katalog je prázdný; archivní ani nepotvrzené termíny se nevydávají za budoucí.
- Média čekají na souhlas a licenci. Texty, nabídky, odkazy a kontaktní e-mail čekají na redakční kontrolu provozovatelkou.
- Theta Healing není popisován jako zdravotní péče. Není aktivní nový formulář, automatická platba ani produkční publikování.
- `noindex,nofollow` zůstává aktivní.

## Zbývající lidské rozhodnutí

1. Potvrdit texty, současný kontakt, nabídky, odkazy, budoucí termíny a případná média.
2. Lokální policy v `VYVOJ_POLICY.json` stále popisuje GitHub Pages jako publikační cíl a Actions jako nepotřebné, zatímco tato feature větev má funkční Actions a chráněný Vercel preview. Před změnou publikační cesty nebo produkčním uvolněním musí vlastník rozhodnout, který kontrakt platí; v tomto běhu nebyl přepisován.
3. Úplná inventura starých URL a schválená 301 mapa, veřejný SEO audit a produkční přejímka zůstávají budoucí prací. Bez merge, produkčního deploye, DNS či Blogger mutace.
