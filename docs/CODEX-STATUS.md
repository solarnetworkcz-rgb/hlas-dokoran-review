# Implementační status — Mon Akirah / Hlas Dokořán

Aktualizováno: 20. 12. 2026, 14:58 UTC

## Stav projektu

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`, větev `feat/mon-akirah-public-site-prototype-20261220`.
- Předávací web je v `site/` jako Astro + TypeScript. Původní rootová prezentace a Blogger zůstaly beze změny.
- PR #3 je otevřený draft proti `main`; nic nebylo sloučeno. Aplikační změny jsou v commitu `27d482bb4e25fe05d7f5d74657ad939119ee61ab`.
- Vercel projekt `hlas-dokoran-preview` je v týmu `solarnetworkcz-4760`, s root adresářem `site`, Astro, Node 24 a build příkazy z `site/package.json`.
- Preview větev: `feat/mon-akirah-public-site-prototype-20261220`. Funkční preview alias:
  `https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app`
  Konkrétní ověřený deployment: `dpl_EqDmRi6oDX9XcPQHFfcoUrPNn1k4`, zdrojový SHA `27d482bb4e25fe05d7f5d74657ad939119ee61ab`, stav READY. Kořen i `/akce/` vrátily HTTP 200.
- Vercel preview je chráněn výchozí týmovou SSO ochranou. Není připojena vlastní doména. Stránky mají `noindex,nofollow`.
- Vercel vytvoření projektu vyvolalo nejprve neúspěšný pokus z `main`, označený jako production. Skončil před buildem chybou chybějící složky `site/`; aplikace se z něj nezkompilovala. Vercel přiřadil alias `https://hlas-dokoran-preview-git-main-solarnetworkcz-4760.vercel.app`, který nyní zobrazuje stránku Vercel „Deployment has failed“, nikoli web. Alias zůstává přiřazený k neúspěšnému deploymentu; Vercel konektor nenabízí jeho odstranění a Cloud browser runtime v tomto tasku nelze spustit. Funkční feature preview je oddělené a ověřené. V `site/vercel.json` je `main` automaticky vypnutý.
- Původní Figma návrh byl přečten přes konektor: file key `YPgHmFKL05GnnBsjYrYAH7`, frame `1:2`. Implementace přebírá krémové pozadí, růžové a švestkové plochy, Inter, širokou titulní kompozici a karty nabídek. Fotografie nebyly přidány bez schválených práv.

## Obsah a bezpečné hranice

- Web má osm rout: úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt, plus stránku 404.
- Kalendář čte jediný zdroj `prototype/content/events.json`; nejsou do něj doplněny smyšlené ani nepotvrzené termíny.
- Texty, e-mail, termíny a případná média čekají na kontrolu provozovatelkou. Theta Healing není popisován jako zdravotní péče; galerie neobsahuje neověřené fotografie.
- Zachovat `noindex` až do obsahové přejímky. Neprovádět merge, produkční nasazení, změnu DNS ani Bloggeru bez samostatného schválení.

## Ověření

- `npm ci`, `npm run check`, `npm test` (3/3), `npm run build` (9 statických stránek): PASS.
- `python3 scripts/check_prototype.py`: PASS, 24 odkazů a obsahové guardy.
- `python3 scripts/check_events.py`: PASS, prázdný aktuální katalog a 6 validačních fixtures.
- Playwright smoke původního prototypu i nové aplikace na desktopu a mobilu: PASS. Nový web ověřuje devět rout, interní odkazy, navigaci, klávesnici a noindex.
- axe-core nad všemi devíti routami: PASS, nula porušení WCAG 2.1 A/AA.
- Lighthouse pro lokální web: Performance 100, Accessibility 100, Best Practices 100, SEO 60. SEO audit indexovatelnosti záměrně neprojde kvůli `noindex,nofollow`.
- `git diff --check`: PASS.
- GitHub Actions `Prototype smoke checks`, run 50640286914 na branch head `a082707`: PASS. Combined status dále obsahuje CircleCI check ERROR, protože repozitář nemá CircleCI konfiguraci; to neovlivnilo úspěch GitHub Actions.
- Vercel deployment z feature SHA je READY; živé načtení kořene i `/akce/` vrátilo 200 a zachovalo meta noindex.
- Vercel build při instalaci balíčků hlásil 4 středně závažné npm audit nálezy přes větev Astro → SVGO → css-select/css-what. `npm audit` navrhuje automatický fix downgradovat Astro na 5.15.9 (major downgrade z používané 7.5.2); závislosti nebyly měněny bez ověření kompatibility.

## Další kroky po předání

1. Provozovatelka zkontroluje texty, správnost kontaktní adresy a nabídky.
2. Doplní pouze schválená média se souhlasy a licencemi a ověřené budoucí termíny.
3. Po obsahové přejímce lze připravit návrh přesměrování a samostatný plán produkce; do té doby zůstává PR draft a Blogger/DNS beze změny.

## Cloud prostředí

Aktuální Cloud environment hlásí běžící stav a shodný source/latest published config version. Jeho runtime nebyl tímto webovým nasazením měněn. Při zakládání dalšího tasku zkontrolovat pin repozitáře proti aktuálnímu branch HEAD.
