# Implementační status — Mon Akirah / Hlas Dokořán

Stav ověřený 20. 12. 2026, 19:37 UTC. Aplikační změna je na feature větvi v commitu `055415cf554fa530361c4fb421d4b6a81f74f9e2`; po něm následuje dokumentační aktualizace. Přesný aktuální HEAD je vždy vidět v [PR #3](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3).

## Repo, větev a přejímací hranice

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`; aplikace Astro + TypeScript je v `site/`.
- Pracovní větev: `feat/mon-akirah-public-site-prototype-20261220`.
- PR #3 je otevřený jako draft proti `main`; není sloučený. Původní web, Blogger, `main`, produkční alias ani DNS se neměnily.
- Aktivní zdrojový kontrakt v `VYVOJ_POLICY.json` stále popisuje GitHub Pages a vypnuté GitHub Actions. Tato feature aplikace používá existující izolovaný Vercel preview a má úspěšný GitHub smoke workflow. Před změnou produkční publikační cesty musí vlastník rozhodnout, který kontrakt platí; preview tím blokováno není.

## Design a obsah

- Figma soubor `YPgHmFKL05GnnBsjYrYAH7`, rám `1:2`. Úvod zachovává krémový základ, tlumený růžový panel, švestkový text, hlavní nadpis/CTA a tři skupiny nabídek. Figma rám nemá fotografie ani SVG k přenosu.
- Vnitřní stránky sdílejí typografii, záhlaví, navigaci, zvukovou SVG značku, karty, CTA i patičku. Hlavní navigace má pět prioritních cest; patička zpřístupňuje všech osm obsahových stránek.
- Obsahové routy: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie, Kontakt; devátá generovaná stránka je 404.
- Galerie je bez fotografií, dokud nebudou potvrzeny licence a souhlasy. Hudební stránka ukazuje osm ověřených názvů písní, ale nepoužívá neověřené nahrávky nebo obal alba. Nebyl přidán falešný přehrávač.
- Kalendář `prototype/content/events.json` nemá potvrzené záznamy; staré termíny nejsou prezentovány jako budoucí. Přihlášky vedou na e-mail s instrukcí uvést akci, jméno, e-mail a telefon; platba až po potvrzení volného místa.
- Veřejný e-mail `hlasdokoran@seznam.cz` i starší nabídky a odkazy čekají na potvrzení provozovatelkou. Theta Healing je bez zdravotních tvrzení a nenahrazuje zdravotní péči.
- Všechny stránky zachovávají `noindex,nofollow`.

## Ověření aplikace na `055415c`

- `npm run check`: PASS, 0 chyb, varování a hints.
- `npm test`: PASS, 4/4.
- `npm run build`: PASS, 9 statických rout.
- `npm audit --omit=optional`: PASS, 0 zranitelností.
- `python3 scripts/check_prototype.py`: PASS, 24 odkazů, 19 ID, subpath/anchors/language/noindex.
- `python3 scripts/check_events.py`: PASS, 0 záznamů, schéma a 6 platných/neplatných fixtures.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py`: PASS, 9 rout, 11 lokálních odkazů/assetů, 9 hlubokých odkazů, navigace, klávesnice, noindex a desktop/mobil bez overflow nebo chyb konzole.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`: PASS, axe-core WCAG 2.1 A/AA, 9 rout, 0 porušení.
- `git diff --check`: PASS; tracked změny neobsahují build output.
- GitHub Actions na přesném SHA: push run [50670233871](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50670233871) a pull request run [50670238559](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50670238559) — oba SUCCESS.

## Vercel preview

- Projekt `hlas-dokoran-preview`, ID `prj_bZ8XZOAEnb6agToePcFnSY6o2lzk`, tým `solarnetworkcz-4760`; nasazení je mimo produkční target.
- Aplikační commit `055415c` má deployment `dpl_Fv6h8MEXvenkUXQnWe7vMPgrrXgi`, stav READY, přesná větev i SHA souhlasí. [Otevřít chráněný preview](https://hlas-dokoran-preview-4uxl02a1e-solarnetworkcz-4760.vercel.app/).
- Ověřený HTTP smoke přes autentizovaný Vercel přístup: všech 9 rout HTTP 200, správný titul, právě jeden H1, meta `noindex,nofollow` a response header `x-robots-tag: noindex`.
- Vercel SSO zůstává zapnuté; preview se zobrazuje uživatelům s přístupem k týmu. Produkční deployment, vlastní doména a indexace nebyly změněny.

## Před případnou produkční publikací

1. Provozovatelka schválí texty, současný kontakt, aktuální podobu nabídky a externí odkazy.
2. Doplní se jen potvrzené termíny a média s licencí a souhlasem; poté se schválí i archivní migrace/301 mapa.
3. Vlastník vyřeší rozpor mezi Pages kontraktem lokální policy a Vercel projektem.
4. Teprve po výslovné přejímce lze rozhodnout o merge, publikační doméně a odstranění noindex.
