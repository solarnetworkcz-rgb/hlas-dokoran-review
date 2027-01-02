# Implementační status — Mon Akirah / Hlas Dokořán

## Aktuální implementační snapshot — 2. 1. 2027

- **Repo / větev:** `solarnetworkcz-rgb/hlas-dokoran-review`, `feat/hlas-information-architecture-date-validation-20270101`. Aplikační zdrojový stav v tomto snapshotu odpovídá commitu `d220f39d81b574a7223c268d36f24ebab3cf1222`; následné commity `6434b118bbe1860c63e84c8faebf875b6de81a5e` a `e48d1ea8f238da10d19806608447be8dcc136b57` obsahují pouze dokumentační aktualizace.
- **PR #5** zůstává otevřený jako draft vůči `feat/mon-akirah-public-site-prototype-20261220`. Nejsou otevřená review vlákna ani podaná review.
- **Zákaznický náhled:** [hlas-dokoran-zakaznicky-nahled.vercel.app](https://hlas-dokoran-zakaznicky-nahled.vercel.app/), neprodukční, bez přihlášení, `noindex,nofollow`. Galerie v živém náhledu zpřístupňuje 119 dochovaných materiálů ve čtyřech tématech (77 / 28 / 3 / 11), ve skupinách podle zdrojů, s velkým prohlížečem a odkazy k původním záznamům.
- **CI pro HEAD `6434b118bbe1860c63e84c8faebf875b6de81a5e`:** Vercel SUCCESS; CircleCI `verify-site` a `browser-qa` SUCCESS.
- **Samostatný výběr fotografií z již začleněných originálů:**
  - Úvod — skupina při společném hlasovém setkání: `site/src/pages/index.astro`, `/assets/59914320f3c6410c2f1281c631bae795ca4c0092ba8d7d712ab50c5fb395a50c.jpg`.
  - O mně — Mon Akirah při zpěvu na scéně: `site/src/pages/o-mne/index.astro`, `/assets/fce9c0df317dd27aee11d5d990d11b5715ce2912608bdf9e46087ce347523d5f.jpg`.
  - Práce s hlasem — Mon při setkání Kruhu Znění: `site/src/pages/prace-s-hlasem/index.astro`, `/assets/28f088141a4dfbd069e531d2f51fd0aaa3f417f51bd97f1d3b783601c418c323.jpg`.
  - Hudba — původní obrazový materiál alba Volám Světlem: `site/src/pages/hudba/index.astro`, `/assets/b3d066f15d75483c9a8f3ce3a22eb599390f3e8bd57a03bfbce6b3d55a528cd0.jpg`.
- **Facebook fotografie:** samostatný draft PR #6 eviduje 27 permalinků, ale žádný ověřený originální soubor. Při veřejné kontrole stránka po odmítnutí volitelných cookies skončila na formuláři k přihlášení; obsah fotografií nebyl dostupný. Nic z těchto odkazů nebylo přidáno do webu.
- **Přejímka:** čtyři vybrané fotografie jsou už začleněné. Starší audit eviduje 119 obnovených ze 121 unikátních obrazových originálů Bloggeru; dva originály zůstávají nevyřešené a aktuální větev neobsahuje jejich jednoznačné přiřazení ke zdrojům. Nejsou nahrazené odhadem. Dále zbývá zákaznická obsahová kontrola. Před použitím Facebook fotografií je nutné ověřit originály, zdroj, souhlas a práva; produkční vydání zůstává oddělené.

Níže uvedený text je historický stav z 20. 12. 2026 a jeho testy se vztahují pouze k tehdy uvedeným SHA.

## Historický záznam — 20. 12. 2026

Stav ověřený 20. 12. 2026, 21:57 UTC. Nejnovější aplikační změna rozšiřuje browser a přístupnostní kontroly pro tři vizuální styly; je v commitu `4bc3bd665b7c702dbe1fa344ed4e82e29b8aa375`. Audit všech 63 Blogger URL je doložen v `MIGRATION-CONTENT-AUDIT.md` a CSV. PR #3 zůstává otevřený jako draft; jeho aktuální SHA je autoritativní.

## Repo, větev a přejímací hranice

- Repo: `solarnetworkcz-rgb/hlas-dokoran-review`; aplikace Astro + TypeScript je v `site/`.
- Pracovní větev: `feat/mon-akirah-public-site-prototype-20261220`.
- PR #3 je otevřený jako draft proti `main`; není sloučený. Původní web, Blogger, `main`, produkční alias ani DNS se neměnily.
- Aktivní zdrojový kontrakt v `VYVOJ_POLICY.json` stále popisuje GitHub Pages a vypnuté GitHub Actions. Tato feature aplikace používá existující izolovaný Vercel preview a má úspěšný GitHub smoke workflow. Před změnou produkční publikační cesty musí vlastník rozhodnout, který kontrakt platí; preview tím blokováno není.

## Design a obsah

- Figma soubor `YPgHmFKL05GnnBsjYrYAH7`, rám `1:2`. Úvod zachovává krémový základ, tlumený růžový panel, švestkový text, hlavní nadpis/CTA a tři skupiny nabídek. Figma rám nemá fotografie ani SVG k přenosu.
- Vnitřní stránky sdílejí typografii, záhlaví, navigaci, zvukovou SVG značku, karty, CTA i patičku. Hlavní navigace má pět prioritních cest; patička zpřístupňuje všech osm obsahových stránek.
- Hlavička nabízí tři konzistentní styly: Jemný (původní Figma směr), Editorial (inkoust, měď, patkové nadpisy) a Ateliér (len, šalvěj, měkké tvary). Volba se ukládá v prohlížeči; přímé adresy `?style=editorial` a `?style=atelier` fungují i bez lokálního úložiště.
- Zdrojované zásady návrhu, použitelnosti a kontrastu jsou v [DESIGN-DIRECTIONS.md](DESIGN-DIRECTIONS.md).
- Obsahové routy: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie, Kontakt; devátá generovaná stránka je 404.
- Galerie je bez fotografií, dokud nebudou potvrzeny licence a souhlasy. Hudební stránka ukazuje osm ověřených názvů písní, ale nepoužívá neověřené nahrávky nebo obal alba. Nebyl přidán falešný přehrávač.
- Kalendář `prototype/content/events.json` nemá potvrzené záznamy; staré termíny nejsou prezentovány jako budoucí. Přihlášky vedou na e-mail s instrukcí uvést akci, jméno, e-mail a telefon; platba až po potvrzení volného místa.
- Veřejný e-mail `hlasdokoran@seznam.cz` i starší nabídky a odkazy čekají na potvrzení provozovatelkou. Theta Healing je bez zdravotních tvrzení a nenahrazuje zdravotní péči.
- Všechny stránky zachovávají `noindex,nofollow`.

## Ověření změny stylových kontrol na `4bc3bd6`

- `npm run check`: PASS, 0 chyb, varování a hints.
- `npm run build`: PASS, 9 statických rout.
- `git diff --check`: PASS.
- `npm ci`: PASS, 270 balíčků; `npm run check`: PASS, 0 diagnostik; `npm test`: PASS, 4/4; `npm run build`: PASS, 9 statických rout.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_smoke.py`: PASS, 9 rout, přímé URL stylů, uložení a přechod mezi routami, kontrola všech 3 stylů při šířce 320 px a bez chyb konzole.
- `CHROMIUM_PATH=/usr/bin/chromium python3 scripts/site_a11y.py`: PASS, WCAG 2.1 A/AA axe kontrola 27 kombinací rout a stylů plus 3 otevřené nabídky stylů, 0 porušení.
- Desktopové snímky Editorial a Ateliér a mobilní snímek Ateliéru byly pořízeny a vizuálně zkontrolovány; mobilní rozvržení se skládá bez horizontálního přetečení.
- GitHub Actions push run [50682800295](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50682800295) a PR run [50682805197](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/actions/runs/50682805197) — oba SUCCESS na přesném SHA `4bc3bd6`.
- Vercel preview pro tento SHA je READY: deployment `dpl_Fdhk316PH3DXzfifHRCruMJAoeAZ`, URL `https://hlas-dokoran-preview-9fkof2xpl-solarnetworkcz-4760.vercel.app/`, projekt `hlas-dokoran-preview`. Deployment je chráněný týmovým SSO.
- GitHub combined status současně hlásí `CircleCI Pipeline: error` pro `4bdd20c`, `4bc3bd6`, `1e007d6` i základní `main` SHA `b700767`; repo neobsahuje `.circleci/config.yml`. GitHub Actions push/PR workflow jsou zelené a Vercel status úspěšný. Detail CircleCI pipeline #44 není z této relace dostupný, takže tento externí status zůstává neprozkoumaný; vlastník může ověřit nebo odpojit zastaralou CircleCI integraci.

## Historické ověření aplikace na `055415c`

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
- Aktuální commit `4bc3bd6` má READY deployment `dpl_Fdhk316PH3DXzfifHRCruMJAoeAZ` na přesné větvi a SHA. [Otevřít chráněný preview](https://hlas-dokoran-preview-9fkof2xpl-solarnetworkcz-4760.vercel.app/).
- Ověřený HTTP smoke přes autentizovaný Vercel přístup byl spuštěn na dřívějším UI SHA `61d8a77`: všech 9 rout HTTP 200, správné titulky, tři volby stylu a zachované meta `noindex,nofollow`. Novější commit `4bc3bd6` mění pouze testovací skripty; nový deployment je READY, ale chráněné HTTP kontroly nebyly po jeho vytvoření zopakovány.
- Dřívější preview `055415c` a `61d8a77` zůstávají historickými kontrolami; aktuální preview je `4bc3bd6`.
- Vercel SSO zůstává zapnuté; preview se zobrazuje uživatelům s přístupem k týmu. Produkční deployment, vlastní doména a indexace nebyly změněny.

## Zbývající úkoly a blokátory

| Oblast | Stav | Další krok |
| --- | --- | --- |
| Web, tři styly, responzivita a přístupnostní/browser regresní kontroly | Hotovo pro draft | Zachovat běh kontrol v CI; případné další připomínky řešit proti preview. |
| Externí CircleCI status | Chybový status je i na base `main`, repo nemá CircleCI config | Vlastník ověří pipeline/integraci; GitHub Actions zůstává aktivní a zelené. |
| Texty, e-mail, nabídka a externí odkazy | Čeká na provozovatelku | Potvrdit aktuálnost a přesné znění. |
| Kalendář | Bez potvrzených budoucích akcí | Doplnit pouze ověřené termíny, cenu, místo a registrační pokyny. |
| Fotografie, obal alba a audio/video | Chybí ověřený souhlas/licence | Dodat vybrané originály a potvrdit oprávnění k jejich zveřejnění. |
| Migrace 63 Blogger URL | Všech 63 zdrojů živě načteno, ale 32 nemá ani pracovní cíl; práva a přesměrování nejsou schválené | Majitelka rozhodne zachovat/aktualizovat/archivovat; poté potvrdit 63→cílovou mapu a média. Důkazy jsou v [MIGRATION-CONTENT-AUDIT.md](MIGRATION-CONTENT-AUDIT.md). |
| Produkční cíl | Konflikt lokální policy (Pages/Actions) a preview (Vercel) | Vlastník určí platformu a schválí publikaci; do té doby zůstává pouze chráněný preview a `noindex,nofollow`. |
| Přejímka a release | Záměrně neuzavřeno | Draft PR #3 ponechat otevřený; merge, produkce, DNS a Blogger vyžadují samostatnou výslovnou přejímku. |

## Před případnou produkční publikací

1. Provozovatelka schválí texty, současný kontakt, aktuální podobu nabídky a externí odkazy.
2. Doplní se jen potvrzené termíny a média s licencí a souhlasem; poté se schválí i archivní migrace/301 mapa.
3. Vlastník vyřeší rozpor mezi Pages kontraktem lokální policy a Vercel projektem.
4. Teprve po výslovné přejímce lze rozhodnout o merge, publikační doméně a odstranění noindex.
