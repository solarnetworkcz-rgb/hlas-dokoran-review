# Předání pro další Codex — Mon Akirah / Hlas Dokořán

Aktuální stav: 20. 12. 2026 UTC. Nejdřív si přečti `AGENTS.md`, `DEVELOPMENT_LESSONS.md`, `VYVOJ_POLICY.json`, `docs/CODEX-HANDOFF.md` a tento dokument.

## Repo, větev a PR

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`.
- Větev: `feat/mon-akirah-public-site-prototype-20261220`.
- Aplikační commit: `27d482bb4e25fe05d7f5d74657ad939119ee61ab`.
- PR #3: https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3 — otevřený draft proti `main`, bez merge.
- Původní `prototype/` zůstává zachovaný; nová Astro aplikace je v `site/`. Rootová zákaznická prezentace se neupravovala.

## Co je hotové

- Osm stránek Astro: úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt; plus 404.
- Responzivní rozvržení vycházející z dostupného návrhu Figma. Soubor `YPgHmFKL05GnnBsjYrYAH7`, frame `1:2`; krémová/růžová/švestková paleta, Inter, nabídky v kartách.
- Kalendář používá `prototype/content/events.json` jako jediný zdroj. Katalog neobsahuje nepotvrzené termíny a testy kontrolují oddělení budoucích akcí od archivu.
- Všechny stránky jsou `noindex,nofollow`. Fotografie nejsou přidány bez potvrzení práv. Kontakt, texty a nabídka čekají na vlastnickou redakční kontrolu.
- Produkční Blogger, DNS a rootová prezentace zůstaly beze změny.

## Vercel preview

- Projekt: `hlas-dokoran-preview`, Vercel project ID `prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, tým `solarnetworkcz-4760`.
- Projekt je napojený na `solarnetworkcz-rgb/hlas-dokoran-review`, root directory `site`, Astro, Node 24, `npm ci`, `npm run build`, výstup `dist`.
- Funkční feature-branch preview alias:
  https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app
- Ověřený deployment `dpl_EqDmRi6oDX9XcPQHFfcoUrPNn1k4`, READY, ze SHA `27d482bb4e25fe05d7f5d74657ad939119ee61ab`. Kořen a `/akce/` vrátily HTTP 200.
- Nejnovější branch preview deployment `dpl_23Yzqa2KqkvA5amJQjahTKHbH6Pc`, READY, ze SHA `dbf8a986d7aec7f88c6750c0edc01a853dc7a373` (dokumentační commit nad nezměněným webem). Stejný branch alias nyní ukazuje na tento build; kořen i `/akce/` vrátily 200.
- Preview dědí týmovou SSO ochranu; není připojena vlastní doména. V nastavení projektu je vypnut Vercel preview feedback; další deployment jej převezme.
- Poznámka k prvnímu pokusu: při vytvoření projektu Vercel skutečně spustil build `main` s target `production`, ačkoliv nástroj jej popsal jako preview. Build skončil před kompilací, protože `main` neobsahuje root složku `site/` (`NOW_SANDBOX_WORKER_ROOTDIR_NOT_EXIST`). Alias `https://hlas-dokoran-preview-git-main-solarnetworkcz-4760.vercel.app` zůstal přiřazen k této chybové deployment kartě a zobrazuje Vercel failure page bez obsahu webu. Konektor nenabízí operaci pro odebrání aliasu a Cloud browser runtime se nepodařilo spustit; jeho vyčištění zůstává otevřeným úklidovým bodem. Funkční feature preview je oddělené a neobsahuje produkční obsah. V `site/vercel.json` jsou automatické deploymenty `main` vypnuty. Nepovyšovat preview ani nepřidávat další produkční alias.

## Ověření

- `cd site && npm ci && npm run check && npm test && npm run build`: PASS, 3/3 testy a 9 stránek.
- `python3 scripts/check_prototype.py`: PASS (24 odkazů a obsahové guardy).
- `python3 scripts/check_events.py`: PASS (6 fixtures).
- `python3 scripts/site_smoke.py`: PASS na devíti routách, desktopu i mobilu.
- `python3 scripts/site_a11y.py`: PASS, axe-core bez porušení WCAG 2.1 A/AA.
- GitHub Actions `Prototype smoke checks`, run 50640286914 na SHA `a082707`: PASS. Legacy CircleCI status je ERROR, protože v repozitáři není CircleCI konfigurace.
- Vercel build hlásil 4 střední npm audit nálezy přes Astro/SVGO/css-select/css-what. Automatický audit fix navrhuje downgrade Astro na 5.15.9 z 7.5.2; nebyl proveden bez kompatibilitního ověření.
- Lighthouse: Performance 100, Accessibility 100, Best Practices 100, SEO 60; nižší SEO je očekávaný výsledek noindex na pracovním webu.
- Live Vercel preview: root i `/akce/` HTTP 200; stránky posílají meta `noindex,nofollow` i response header `x-robots-tag: noindex`.

## Příkazy pro další úpravy

```bash
cd /workspace/hlas-dokoran-review
cd site
npm ci
npm run check
npm test
npm run build
cd ..
python3 scripts/check_prototype.py
python3 scripts/check_events.py
python3 scripts/site_smoke.py
python3 scripts/site_a11y.py
```

Po dalším pushi ověř GitHub Actions, aktuální Vercel preview a přesný SHA; dokumentace `docs/CODEX-STATUS.md` je zdroj průběžného přehledu. PR ponech jako draft.

## Zbývající lidská přejímka

- Potvrdit všechny texty, současný kontakt a informace o službách.
- Přidat pouze autorizované fotografie a záznamy.
- Zveřejnit termíny až po potvrzení pořadatelkou.
- Ponechat noindex do přejímky. Produkční nasazení, změnu DNS, Bloggeru ani merge PR neprovádět v tomto kroku.
