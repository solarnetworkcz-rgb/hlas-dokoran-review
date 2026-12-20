# Předání pro další Codex — Mon Akirah / Hlas Dokořán

Stav k 20. 12. 2026, 18:58 UTC. Před změnou si přečti `AGENTS.md`, `DEVELOPMENT_LESSONS.md`, `VYVOJ_POLICY.json`, `docs/CODEX-HANDOFF.md` a `docs/CODEX-STATUS.md`.

## Repo a draft PR

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`.
- Pracovní větev: `feat/mon-akirah-public-site-prototype-20261220`.
- Ověřený HEAD při aktualizaci: `e7ba8e06f2552bfce200f92877fa0cc70c39860d` (`docs: refresh Hlas Dokořán handoff evidence`).
- Aplikační commit: `54c147a7388dad8bfc69ac7cf602956a9bb56d34`. Novější smoke harness commit `e7524f7fdd68aabcba37d15cc7c4ba7425845bb7` kontroluje relativní i fragmentové odkazy.
- PR #3: https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3 — otevřený draft, proti `main`, bez merge.
- Astro aplikace je v `site/`; původní `prototype/` a rootová prezentace byly zachovány.

## Figma a implementace

- Návrh je v souboru `YPgHmFKL05GnnBsjYrYAH7`, rám `1:2`. Figma read funguje.
- Úvod přebírá krémovou/růžovou/švestkovou paletu, typografický směr, text CTA a tři skupiny: individuální hlas, dílny/kruhy, hudba/koncerty. Odstraněný kruhový dekor nebyl v návrhu.
- Figma rám nemá statické fotografie ani SVG. Žádné cizí dočasné asset URL nezůstaly v kódu. Nadpis a perex používají přirozenou výšku; pevné rozměry z reference Figma MCP na screenshotu překrývaly dvouřádkový text.
- Vnitřní stránky rozšiřují stejný vizuální systém. Odkazy, události a obsah zůstávají zdrojově bezpečné; schválení textů a médií ještě není hotové.

## Vercel preview

- Projekt: `hlas-dokoran-preview`, ID `prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, tým `solarnetworkcz-4760`.
- READY deployment přesného HEAD `e7ba8e06f2552bfce200f92877fa0cc70c39860d`: `dpl_GbecAL1uDjBgz5QoU9gZRZ2AYxWm`.
- Přímá preview URL aktuálního nasazení: https://hlas-dokoran-preview-jv3giqz2l-solarnetworkcz-4760.vercel.app
- Nejnovější ověřený deployment pro testovací commit `e7524f7`: `dpl_Cn6WfKn5UpfTBiyyL4pDo39jMbYT`, READY, https://hlas-dokoran-preview-d6a5ycg9v-solarnetworkcz-4760.vercel.app
- Feature alias: https://hlas-dokoran-preview-git-feat-mon-ak-94e97d-solarnetworkcz-4760.vercel.app
- Autentizovaný Vercel fetch ověřil všech 9 vygenerovaných HTML cest s HTTP 200 včetně `/404.html`; stránky mají meta `noindex,nofollow` i header `x-robots-tag: noindex`.
- Stejný HTTP smoke na aktuálním HEAD potvrdil 200 na všech 9 cestách, správné titulky a obě ochrany proti indexaci.
- Preview je chráněné týmovou SSO. `main` má automatické deploymenty vypnuté. Historický chybný alias z neúspěšného `main` deploymentu zůstal bez zásahu.

## Ověření

- `npm ci`: 270 balíčků; `npm run check`: 0 chyb/varování/hints; `npm test`: 4/4; `npm run build`: 9 rout; `npm audit --omit=optional`: 0 zranitelností.
- `python3 scripts/check_prototype.py`: PASS, 24 odkazů a obsahové guardy.
- `python3 scripts/check_events.py`: PASS, prázdný katalog a 6 fixtures.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py` na `e7524f7`: PASS, 9 rout, 10 lokálních cest/assetů, 9 fragmentových deep linků, navigace, klávesnice, Figma skupiny nabídek, noindex a desktop/mobile bez overflow nebo chyb konzole.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`: PASS, axe-core WCAG 2.1 A/AA, 9 rout, 0 porušení.
- GitHub Actions runy `50664997573`/`50665001817`: SUCCESS na `54c147a`; `50665515627`/`50665518979`: SUCCESS na `e7524f7`. CircleCI hlásí ERROR bez konfigurace v repozitáři.
- GitHub Actions runy `50665962267` (push) a `50665967160` (pull request): SUCCESS na `e7ba8e06f2552bfce200f92877fa0cc70c39860d`.

## Další hranice

- PR #3 zůstává otevřený draft a nesloučený; popis PR byl aktualizován k ověřenému HEAD `e7ba8e0`.
- Při dalším kroku nejprve zkontrolovat stav větve; případné doplnění dokumentace vyvolá nový Vercel preview deployment.
- K obsahové přejímce potřebuje provozovatelka schválit texty, současný kontakt, odkazy, budoucí termíny a případná média. Zachovat noindex do přejímky.
- Produkční nasazení, merge, změna DNS ani Bloggeru nebyly provedeny.
