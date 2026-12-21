# Předání pro další Codex — Mon Akirah / Hlas Dokořán

Stav ověřený 20. 12. 2026, 21:57 UTC. Nejnovější aplikační změna rozšiřuje kontroly tří stylů; commit `4bc3bd665b7c702dbe1fa344ed4e82e29b8aa375`. Všech 63 Blogger URL je živě načteno a zdokumentováno v obsahovém auditu. [PR #3](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3) zůstává otevřený jako draft a neproběhl merge.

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

## Nejnovější ověření stylů na `4bc3bd6`

- `npm run check`: PASS, 0 diagnostik.
- `npm run build`: PASS, 9 statických rout.
- `git diff --check`: PASS.
- `npm ci`: PASS, 270 balíčků; `npm run check`: PASS, 0 diagnostik; `npm test`: PASS, 4/4; `npm run build`: PASS, 9 statických rout.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py`: PASS, 9 rout, přímé URL stylů, uložení a přechod mezi routami, všechny styly při šířce 320 px a bez chyb konzole.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`: PASS, WCAG 2.1 A/AA axe kontrola 27 kombinací rout a stylů plus 3 otevřené nabídky stylů, 0 porušení.
- Desktopové snímky Editorial a Ateliér a mobilní snímek Ateliéru byly pořízeny a vizuálně zkontrolovány.
- GitHub Actions push run [50682800295](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50682800295) a PR run [50682805197](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50682805197) — oba SUCCESS na přesném SHA `4bc3bd6`.
- Chráněný Vercel preview má deployment `dpl_Fdhk316PH3DXzfifHRCruMJAoeAZ`, stav READY, přesný commit `4bc3bd665b7c702dbe1fa344ed4e82e29b8aa375`: [preview URL](https://hlas-dokoran-preview-9fkof2xpl-solarnetworkcz-4760.vercel.app/). Přístup zůstává chráněný týmovým SSO.
- **CI caveat:** GitHub combined status hlásí `CircleCI Pipeline: error` i na základním `main` SHA `b700767`; repo nemá `.circleci/config.yml`. GitHub Actions běhy výše jsou zelené. Detail CircleCI pipeline #44 není z této relace dostupný; vlastník může ověřit nebo odpojit zastaralou integraci.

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

- Vercel projekt `hlas-dokoran-preview` (`prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, tým `solarnetworkcz-4760`). Aktuální READY deployment `dpl_Fdhk316PH3DXzfifHRCruMJAoeAZ`, [chráněná URL](https://hlas-dokoran-preview-9fkof2xpl-solarnetworkcz-4760.vercel.app/), přesný SHA `4bc3bd665b7c702dbe1fa344ed4e82e29b8aa375`. Meta `noindex,nofollow` zůstává zachované.
- Lokální `VYVOJ_POLICY.json` stále uvádí Pages jako publikační cíl a Actions jako nepotřebné, zatímco aplikace používá izolovaný Vercel preview. Nerozšiřuj to do produkce bez rozhodnutí vlastníka. Vercel preview může fungovat bez této změny.
- Neprováděj merge, produkční deploy, změnu DNS/domény ani úpravu Bloggeru. Před ostrým spuštěním je potřeba redakční přejímka textů, kontaktu, aktuální nabídky, odkazů a médií a vypnutí `noindex` až po výslovném souhlasu.

## Zbývající práce

- **Bez zásahu provozovatelky:** potvrdit texty, současný kontakt, nabídku, externí odkazy a případné ceny; dodat reálné fotografie/nahrávky s potvrzenými právy; doplnit potvrzené budoucí termíny.
- **Migrace:** všech 63 inventarizovaných Blogger URL bylo živě načteno, HTTP 200; záznamy jsou v [MIGRATION-CONTENT-AUDIT.md](MIGRATION-CONTENT-AUDIT.md) a CSV. U 32 URL stále chybí pracovní cílová stránka; všech 63 řádků čeká na redakční rozhodnutí a schválení mapy. Při kontrole se objevilo 420 obrazových referencí (včetně opakování a ikon) a 77 YouTube linků; licence ani souhlasy ověřené nejsou. Nepřidávej živé redirecty před schválením mapy.
- **Platforma:** lokální `VYVOJ_POLICY.json` uvádí Pages a vypnuté Actions, zatímco izolovaný náhled je na Vercelu. Vlastník musí určit produkční cíl před jakoukoli změnou publikační cesty.
- **Přejímka:** po dokončení owner blokátorů aktualizovat Issue #4 a PR #3. Draft nechat otevřený; neprovádět merge, produkční deploy, DNS ani Blogger změnu.
- **CircleCI:** vyhodnotit externí chybný status; nepřidávat bez důvodu další CI runner, když existující GitHub Actions už spouští všechny kontroly.
- **Další bezpečné vylepšení:** až budou potvrzené údaje o nabídkách a akcích, doplnit na jejich kartách jednotné praktické informace (délka, místo/online, cena, registrace) a ověřit je s provozovatelkou.
