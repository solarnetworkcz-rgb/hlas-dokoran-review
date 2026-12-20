# Předání pro další Codex — Mon Akirah / Hlas Dokořán

Stav ověřený 20. 12. 2026, 20:30 UTC. UI změny jsou v commitu `61d8a77c30bb0f311db54a6b19859e7362998e3b`; případný navazující commit aktualizuje jen tento handoff a stavový dokument. [PR #3](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3) zůstává otevřený jako draft a neproběhl merge.

## Repo a návrh

- Repo `solarnetworkcz-rgb/hlas-dokoran-review`, feature větev `feat/mon-akirah-public-site-prototype-20261220`.
- Astro + TypeScript aplikace v `site/`; původní `prototype/`, rootový web a Blogger zůstávají zachované.
- PR #3 zůstává otevřený jako draft proti `main`, bez merge.
- Figma `YPgHmFKL05GnnBsjYrYAH7`, rám `1:2`. Úvod vychází z typografie, barevnosti, nadpisu/CTA a tří skupin nabídek z návrhu; výšku textu řeší přirozeně kvůli překryvu v pevných rozměrech reference. Statické obrázky ani SVG ve Figmě nejsou.
- Vnitřní routy O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie a Kontakt používají stejný vizuální systém. Odkazování na původní zdroje, obsahová opatrnost a `noindex,nofollow` jsou zachované.
- Přibyl přepínač tří stylů: Jemný (původní Figma směr), Editorial (tmavý inkoust, měď, patkové nadpisy) a Ateliér (len, šalvěj, organické zaoblení). Výběr se ukládá mezi stránkami; `?style=editorial` a `?style=atelier` fungují i při vypnutém localStorage.
- Návrhová rozhodnutí a zdroje NN/g, W3C WAI a web.dev jsou v `docs/DESIGN-DIRECTIONS.md`.

## Ověřený obsah

- `site/src/content/site.ts`: nabídky, navigace, veřejné zdroje, osm názvů skladeb alba a dva koncertní programy.
- `prototype/content/events.json` je jediný zdroj kalendáře; nyní nemá potvrzenou akci. Archivní termíny se nevydávají za budoucí.
- Kontakt je přenesen z původního veřejného webu a musí se před produkcí znovu potvrdit. E-mailová přihláška žádá název akce, jméno a příjmení, e-mail a telefon; na zálohu se čeká do potvrzení místa.
- Galerie čeká na skutečné fotografie se souhlasem. Hudba nemá externí nahrávky ani obal alba bez potvrzených práv. Theta Healing neobsahuje zdravotní tvrzení a není prezentován jako zdravotní péče.

## Nejnovější ověření na `61d8a77`

- `npm run check`: PASS, 0 diagnostik.
- `npm run build`: PASS, 9 statických rout.
- `git diff --check`: PASS.
- GitHub Actions push run [50675972025](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50675972025) a PR run [50675976448](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50675976448) jsou SUCCESS na přesném SHA.
- Chráněný Vercel preview má deployment `dpl_Ek5Wp3MYEzKbmi1DgYAiZx767yar`, stav READY, commit `61d8a77`. Všech devět rout vrátilo HTTP 200; stránky obsahují všechny tři volby stylu a kód pro přímé načtení stylu z query parametru.
- Vizuální screenshot se nepodařilo pořídit: systémový Chromium se v tomto prostředí zasekl a desktopový ovladač nebyl dostupný. Build a HTTP kontrola proběhly, ale interaktivní vizuální kontrola zůstává neprovedená.

## Historické lokální ověření aplikace na `055415c`

Z kořene repozitáře:

```sh
git status --short --branch
git rev-parse HEAD
cd site
npm ci
npm run check
npm test
npm run build
npm run preview -- --port 8766
```

V dalším terminálu z kořene repozitáře spusť `python3 scripts/check_prototype.py`, `python3 scripts/check_events.py`, `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py` a `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`.
- Výsledek: check PASS 0 diagnostics; tests 4/4; build 9 rout; audit 0 vulnerabilities; prototype/events PASS; browser smoke 9 rout, 11 lokálních odkazů/assetů, 9 fragmentů, desktop/mobil/keyboard/noindex bez chyb; axe WCAG 2.1 A/AA 9 rout, 0 porušení.
- GitHub Actions push run [50670233871](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50670233871) a PR run [50670238559](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50670238559) jsou SUCCESS na SHA `055415c`.

## Preview a hranice

- Vercel projekt `hlas-dokoran-preview` (`prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, tým `solarnetworkcz-4760`). Aktuální READY deployment `dpl_Ek5Wp3MYEzKbmi1DgYAiZx767yar`, [chráněná URL](https://hlas-dokoran-preview-lsxyipemo-solarnetworkcz-4760.vercel.app/), přesný SHA `61d8a77`. Všech 9 cest vrátilo HTTP 200; meta `noindex,nofollow` zůstává zachované.
- Lokální `VYVOJ_POLICY.json` stále uvádí Pages jako publikační cíl a Actions jako nepotřebné, zatímco aplikace používá izolovaný Vercel preview. Nerozšiřuj to do produkce bez rozhodnutí vlastníka. Vercel preview může fungovat bez této změny.
- Neprováděj merge, produkční deploy, změnu DNS/domény ani úpravu Bloggeru. Před ostrým spuštěním je potřeba redakční přejímka textů, kontaktu, aktuální nabídky, odkazů a médií a vypnutí `noindex` až po výslovném souhlasu.
