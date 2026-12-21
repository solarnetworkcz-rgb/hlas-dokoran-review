# Codex — hlavní realizační zadání: Mon Akirah / Hlas Dokořán

**Datum:** 20. 12. 2026  
**Cíl:** Dokončit nový, rychlý, přístupný, vizuálně kvalitní a snadno redakčně spravovatelný veřejný web Mon Akirah / Hlas Dokořán. Nejde pouze o analýzu ani o další statickou prezentaci. V bezpečné vývojové větvi implementuj aplikaci, proveď dostupné testy, odstraň zjištěné chyby a připrav skutečnou přejímku a testovací nasazení.

## 1. Autoritativní vstupy a odkazy

- **GitHub:** https://github.com/solarnetworkcz-rgb/hlas-dokoran-review
- **Hlavní vývojová výchozí větev:** `feat/mon-akirah-public-site-prototype-20261220`
- **Implementační PR:** https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/3 (draft, úmyslně bez merge)
- **Prototyp:** `prototype/index.html`; pracovní README `prototype/README.md`.
- **Původní prezentační web Studio 2.1.0:** `index.html` v kořeni repozitáře; musí zůstat beze změny nebo být bezpečně zachován.
- **Základní inventura a plán:** https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/2, soubor `docs/MON-AKIRAH-RESTART-2026-12-20.md` na větvi `docs/mon-akirah-restart-20261220`. Nečekej, že je soubor automaticky dostupný v pracovní větvi: načti ho z uvedené větve a relevantní informace konsoliduj.
- **Figma:** https://www.figma.com/design/YPgHmFKL05GnnBsjYrYAH7 (vytvořen editovatelný koncept landing page, ještě bez schválených fotografií).
- **Zdrojový původní web:** https://hlasdokoran.blogspot.com/
- **Veřejný kontakt na Bloggeru:** https://hlasdokoran.blogspot.com/p/blog-page_97.html
- **Album:** https://hlasdokoran.blogspot.com/p/blog-page_12.html
- **Hlasová dílna:** https://hlasdokoran.blogspot.com/p/blog-page_84.html
- **Základní kalendář:** https://hlasdokoran.blogspot.com/p/blog-page_0.html

### Co již skutečně existuje

- Funkční statický, responzivní **prototyp** v `prototype/index.html` — desktop/mobil, 7 sekcí, přístupná navigace a kontakt přes `mailto`; není to produkční web.
- Jednoduchá statická kontrola znovu načteného GitHub souboru skončila **PASS**: 10 interních kotev, 7 sekcí, základní metadata, žádné skripty/formuláře/externí obrázky. **Playwright, Lighthouse, CI a produkční deployment dosud nejsou ověřené.**
- Přibližně 30 veřejných URL identifikovaných při mapování pomocí Firecrawl; nejde o úplný export všech původních stránek a médií.
- Propojené služby v předchozí konverzaci zahrnují GitHub, Vercel, Figma, Canva, Firecrawl a OpenSEO. **To neznamená, že je Codex automaticky autorizován do těchto služeb.**

## 2. Nejdříve ověř přístupy a skutečný stav

1. Načti repozitář a konkrétní commity/PR, zjisti otevřené větve a konflikty, proveď `git status`, inventuru struktury a dosavadních změn. Nezakládej duplicitní implementace, jestli již někde vznikl další hlavní web.
2. Ověř v **prostředí Codexu**, nikoliv podle tvrzení v zadání, že máš autorizovaný GitHub (read/write), Vercel (read / safe preview deployment), Figmu (read; write dle potřeby), Firecrawl (read) a případně Canva, OpenSEO či Google Drive. Pokud nějaké připojení nemáš, označ **ACCESS_REQUIRED** v PR, pracuj dál na samostatně proveditelném rozsahu. Nikdy nežádej o hesla, API tokeny nebo privátní klíče v issue, commitech ani chatu.
3. Prověř případnou samostatnou kanonickou aplikaci `Hlas Dokořán Studio` v jiném repozitáři / větvi, jestli je dostupná. Tento repozitář `-review` může být jen export prezentace. Nestav souběžný web bez ověření vztahu k jiným zdrojům.
4. Zdokumentuj přesnou situaci v `docs/CODEX-STATUS.md` včetně dostupných přístupů, provedených testů a zbývajících závislostí.

## 3. Realizuj nový web

### Design a obsah
- Vycházej z Figmy a redakčního charakteru značky; spoj kvalitní typografii, jemnou přírodní paletu, prostor, responzivní obrázky, výrazné CTA, ovládání klávesnicí a jasnou navigaci.
- Zatím žádné smyšlené aktuální termíny, ceny, místa, reference nebo citace zákazníků. Obsah přenes pouze se zdrojem, časovým kontextem a označením k ověření.
- Stránky: Úvod, O mně, Práce s hlasem (individuální lekce / Hlas Dokořán / Kruh Znění), Akce a archiv, Hudba (Volám Světlem, Le´HarMonja, koncerty), Theta Healing, Galerie, Kontakt; doplň relevantní provozní dokumenty.
- Respektuj autorská práva k fotografiím, zvuku, videím a textům; v nejistotě pracuj se schválenými placeholdery, nevytvářej falešné fotky osoby nebo předstírané koncertní záběry.
- U Theta Healing používej věcnou formulaci, neuváděj neověřené zdravotní účinky a nevydávej nabízené služby za prokázanou zdravotní léčbu.

### Technologie
- Výchozí volba **Astro + TypeScript + přiměřeně jednoduchá editovatelná obsahová vrstva** (např. soubory v Git s bezpečným redakčním workflow; zvaž vhodný bezplatný CMS). Zvol alternativu pouze s jasným zdůvodněním podle požadavků, stávajících zdrojů a nákladů.
- Nepřidávej placenou databázi, login, formulářový backend nebo externí placený editor bez konkrétní potřeby a schválení.
- Události modeluj jako strukturovaná data s ISO daty, timezone Europe/Prague, stavem návrh/publikováno/zrušeno, kapacitou jen pokud ověřena, pořadím a archivací. Publikuj jako budoucí pouze potvrzené termíny.
- Přihlášky primárně přes e-mail. Na původním webu je **hlasdokoran@seznam.cz**; před produkcí ověřit aktuálnost. Vyžadované informace původní přihlášky: název akce, jméno a příjmení, e-mail, telefon. Pokud zavedeš nový formulář, řeš ochranu osobních údajů, minimalizaci dat, spam, validaci, skutečné doručení a explicitní souhlas s jeho ostrým spuštěním. **Záloha až po potvrzení volného místa; neaktivovat automatickou platbu.**
- Původní obsahové URL inventarizuj a navrhni 301 mapu, ale nepřesměrovávej DNS ani Blogger během vývoje.

### Kvalita a provoz
- Automatické kontroly: typecheck/build/lint, odkazy, obsahové schéma, unit testy, Playwright pro desktop i mobil, klávesnicová navigace, základní a11y (axe), meta/OG, sitemap/robots pro finální doménu, Core Web Vitals / Lighthouse. Nenasazuj roboty indexovat nehotový web.
- CI přes GitHub Actions ve veřejně dostupném runneru, pokud to repozitář a dostupné oprávnění dovolí. Zaznamenávej skutečné výsledky `PASS/FAIL/SKIP/NOT RUN`, nikdy nepovažuj napsaný test za provedený.
- Při nasazení použij **pouze izolovaný preview/staging projekt Vercel**, pokud je přístup dostupný a schválené náklady jsou nulové. Nezasahuj do produkčních aliasů ani DNS. Uveď preview URL až poté, co ji skutečně ověříš.
- Zajisti README s instalací, buildem, redakcí, testy, rollbackem a publikací; žádné tajné údaje do repozitáře.

## 4. Priorita provedení — pracuj bez zbytečných dotazů

A. **Recon / konsolidace**: zjistit kanonický zdroj, stav PR, všech dostupných propojení, chybějící přístupy; krátká status dokumentace.  
B. **MVP**: první úplný funkční web podle schválení obsahu; vyzkoušený mobilní a desktopový layout; správa článků/akcí; správné odkazy.  
C. **Migrace**: katalog původních URL, ověřený obsah, média s licencí, 301 návrh a přístupná navigace.  
D. **Kvalifikace**: skutečné automatizované a prohlížečové testy; oprava chyb; bezpečnostní a redakční revize.  
E. **Předání**: draft PR, testovací náhled (je-li autorizovaný), release checklist, seznam přejímacích bodů pro Mon Akirah.

## 5. Hranice oprávnění (NEPORUŠIT)

- **NO PRODUCTION DEPLOY / NO DNS CHANGE / NO BLOGGER MUTATION** až do výslovného schválení vlastníkem.
- Žádné automatické merge do `main`, mazání historie nebo přepis stávající prezentace.
- Žádné platby, nákupy ani placené hostingové funkce; zjisti skutečné limity bezplatných tarifů.
- Žádné přenášení tokenů/hesel mezi nástroji, žádné publikování neveřejných podkladů bez oprávnění.
- Chybějící přístup neobcházej. Vytvoř konkrétní `ACCESS_REQUIRED` položku s účtem/službou a minimální požadovanou rolí.
- Při nejasném vlastnictví domény `www.HlasDokoran.cz` pouze prověř DNS v read-only režimu.

## 6. Kritéria hotového úkolu

- Existuje aktuální a reprodukovatelně sestavitelná aplikace v jasně určeném kanonickém repozitáři.
- Hlavní stránky a navigace fungují na telefonu i desktopu; ověřené adresy, skutečné fotografie (se souhlasem) nebo transparentní placeholdery.
- Obsah lze upravovat bez zásahu do šablon; události nešíří archivní termíny jako nové.
- Jsou dostupné výsledky CI a browser testů s přesným počtem PASS/FAIL/SKIP.
- Existuje report migrace URL, zdrojů médií a SEO, včetně nevyřešených bodů.
- Testovací náhled je bezpečně přístupný, pokud to dostupná oprávnění dovolují.
- Všechny změny jsou na GitHubu v draft PR se seznamem blokátorů.
- Produkční web i DNS zůstávají nedotčeny až do samostatné schválené přejímky.

**Důležité:** Když nelze vyřešit jednu závislost, pokračuj na ostatních bezpečných úkolech. Nezakonči práci jen plánem — implementuj, testuj, dokumentuj, ukládej skutečné výsledky.