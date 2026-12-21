# Závěrečné předání proudu – Mon Akirah / Hlas Dokořán

**Uzavřeno:** 21. 12. 2026  
**Účel:** bezpečná stabilizační konsolidace. Tento proud dále nevyvíjet a nezavádět změny do produkce.  
**Zaměření:** evidovat skutečně doložený vývoj, předat rozhodovací hranice a odkazy, nezdvojovat implementace.

## Kanonická orientace

- Repo: https://github.com/solarnetworkcz-rgb/hlas-dokoran-review
- `main` dosud obsahuje prezentační web Hlas Dokořán Studio 2.1.0; toto není produkční kód nového webu.
- Realizační větev: `feat/mon-akirah-public-site-prototype-20261220`, draft PR [#3](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3).
- Dokumentační větev: `docs/mon-akirah-restart-20261220`, draft PR [#2](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/2). Tento konsolidační soubor je záměrně zde, aby nezasáhl paralelně pracujícího Codexu do aplikační větve.
- Realizační zadání Codexu: [issue #4](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/issues/4) a `docs/CODEX-HANDOFF.md` na realizační větvi.
- Figma koncept: https://www.figma.com/design/YPgHmFKL05GnnBsjYrYAH7 (původní rám 1:2).
- Původní veřejný web: https://hlasdokoran.blogspot.com/
- Izolovaný Vercel projekt: `hlas-dokoran-preview`; poslední URL/ID kontrolovat přímo ve Vercelu, náhled je chráněn týmovým SSO.
- Rozpracované artefakty: `prototype/`, `site/`, `docs/CODEX-STATUS.md`, `docs/MIGRATION-CONTENT-AUDIT.md`, `docs/MIGRATION-CONTENT-AUDIT.csv`, `docs/DESIGN-DIRECTIONS.md`, `scripts/`.

## Důležité ověřené stavy

1. **21. 12. 2026 při závěrečné kontrole** měla realizační větev HEAD `ef129b91fce89a5ec028d29a4d21d1101496c90e` s commit message `fix(events): reject impossible calendar days` a změnami v `site/src/lib/events.ts` a `site/tests/events.test.mjs`, autor `codex`. Je to **pozorovaný průběžný HEAD**, ne trvale zamčená verze — konsolidační proud jej musí načíst znovu.
2. Na tomto HEAD hlásilo GitHub combined status `Vercel: success`, ale `CircleCI Pipeline: error` (pipeline 47). Úspěch Vercelu není náhrada za plnou regresi HEAD. Poslední podrobný report v `docs/CODEX-STATUS.md` popisuje především starší ověřený commit `4bc3bd665b7c702dbe1fa344ed4e82e29b8aa375` a starší preview. **Nevydávat PASS z předchozího SHA za PASS současného HEAD.**
3. Dokumentace uvádí na starším `4bc3bd6`: `npm ci` PASS; `npm run check` PASS (0 diagnostik), `npm test` PASS 4/4, `npm run build` PASS 9 statických rout, Chromium smoke PASS, axe WCAG 2.1 A/AA PASS na 27 kombinacích rout a tří stylů; GitHub Actions push/PR SUCCESS. Tyto výsledky je nutné proti novému SHA případně zopakovat.
4. Existuje aplikace Astro + TypeScript v `site/`, nikoli jen původní statický prototyp. Používá obsahové stránky: Úvod, O mně, Práce s hlasem, Akce, Hudba, Theta Healing, Galerie, Kontakt; build také generuje 404.
5. Údaje o akcích mají jediný zdroj `prototype/content/events.json`, aktuálně `[]`, takže **neexistují potvrzené budoucí termíny**. Data vyžadují ISO timestamp s offsetem, `Europe/Prague` a stav; zobrazují se jen `published`, historické jsou archivované.
6. Vizuální styly **Jemný, Editorial, Ateliér** jsou zavedeny v Astro webu a dle předchozího reportu testovány i na mobilním rozložení.
7. Firecrawl audit `docs/MIGRATION-CONTENT-AUDIT.md` uvádí **63/63 živě načtených Blogger URL s HTTP 200**. Z toho 32 stále nemá ani pracovní cílovou adresu; přesměrování 301 proto nejsou připravena ke schválení. 151 unikátních obrazových URL a 66 unikátních YouTube URL jsou **odkazy nalezené v obsahu**, nikoliv schválené licencované podklady.
8. Původní kontaktní postup: e-mailové přihlášení; **platba zálohy teprve po potvrzení volného místa**. Kontaktní údaje, nabídky, ceny a termíny před finálním vydáním ověřit s provozovatelkou.
9. Původní Blogger, produkční doména, DNS, `main` a produkční alias nebyly podle dosavadního stavu měněny. Cílová aplikace má `noindex,nofollow`.
10. `VYVOJ_POLICY.json` na repo úrovni uvádí GitHub Pages a vypnuté GitHub Actions, zatímco nová feature větev používá GitHub Actions a oddělený Vercel preview. **Rozpor politiky publikování musí být výslovně vyřešen před produkcí.**

## Stabilizační pořadí dalších kroků

1. Znovu načíst **aktuální** HEAD, všechny otevřené PR a CI výsledky; nezakládat paralelní duplicate větve ani nevracet změny na starší SHA.
2. Spojit požadavky z issue #4, handoff dokumentu, migračního auditu a `docs/CODEX-STATUS.md` do jednoho auditního ledgeru; při rozhodnutí uvádět přesné SHA.
3. Vyhodnotit CircleCI pipeline 47 a souvislost s chybovým statusem i na `main`; pokud není pod správou projektu, doložit a rozhodnout, jak s integrací naložit. Bez důkazů ji neignorovat.
4. Zopakovat plnou regresi na finálním kandidátském SHA (check, unit, build, site smoke, axe, preview HTTP, bezpečnost, obsahové schéma).
5. Vyjasnit hosting: zachování policy GitHub Pages vs. Vercel preview a případný produkční Vercel, bez změny DNS před souhlasem.
6. Získat od provozovatelky souhlas s texty, veřejným kontaktem, termíny, právy k fotografiím/hudbě/videu a pravidly pro storno; do té doby nepřebírat materiály jako schválené.
7. Dokončit klasifikaci 63 historických URL a schválit migrační/301 mapu, včetně zachování relevantního obsahu a archivu.
8. Dodat přejímací report `PASS/FAIL/SKIP/NOT RUN`, chráněné preview a návrh rollbacku; teprve potom uvažovat o merge/produkci.

## Striktní bezpečnostní režim

- **RELEASE HOLD / NO PRODUCTION DEPLOY / NO DNS CHANGE / NO BLOGGER MUTATION**.
- Nedělat automatický merge ani odstraňovat `noindex` bez schválení.
- Nezveřejnit placené nebo licenčně nejisté položky, nedoplňovat neověřené fotografie, termíny, ceníky ani medicínská tvrzení.
- Codex musí mít samostatně autorizovaná připojení ke GitHubu, Vercelu, Figmě a případně Firecrawl / Canvě / OpenSEO. Pouhá připojení v tomto chatu neprokazují jeho práva. Žádné tokeny v repozitáři.
- Tento proud je **uzavřený jako zdroj předávacích podkladů**. Další implementaci a testy provádí samostatný konsolidační pracovní proud, nikoli tento chat.

## Podklady, které nejsou součástí GitHubu

- Editovatelný Figma návrh je uložen v samostatné službě; v GitHubu je odkaz a popis, nikoli kompletní export vrstev.
- Původní fotografie, nahrávky a videa nejsou migrovány do repozitáře bez právního/redakčního schválení.
- Chráněný Vercel náhled je externí deployment; GitHub uchovává jeho identifikaci a vývojový kód, nikoli produkční přístupy.

**Výstup tohoto uzavření:** předání konsolidační stabilizaci bez zásahu do pokračující práce Codexu.
