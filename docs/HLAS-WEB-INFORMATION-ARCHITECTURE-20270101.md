# Hlas Dokořán — informační architektura a implementační kontrakt (2027-01-01)

Status: návrh pro oddělenou implementační větev; bez produkčního publikování. Autoritativní původní obsah: veřejný Blogger a inventář 63 URL, ne generované marketingové texty. Zákaznický Wix/Vercel recovery je paralelní větev; nepřepisovat bez porovnání.

## Smysl a cílové skupiny
Hlas Dokořán představuje Mon Akirah, individuální práci s hlasem, hlasové dílny a kruhy, hudbu, koncerty a setkávání. Primární návštěvník chce zjistit: co to je, zda je to pro něj, kde/kdy se setkat a jak kontaktovat pořadatelku. Druhá skupina hledá nahrávky, fotografie, historii, původní články nebo reference. Třetí hledá konkrétní informace o Theta Healing; ponechat jako samostatnou sekundární sekci, bez zdravotních slibů.

## Navigační strom
- Úvod / — stručné poslání, dvě hlavní CTA „Prozkoumat práci s hlasem“ a „Aktuální akce“, tři nabídky, krátký medailon, hudební ukázky pouze s ověřenými právy, kontakt.
- Práce s hlasem /prace-s-hlasem/ — pro koho; individuální setkání; Hlas Dokořán; Kruh Znění; co očekávat; jak se přihlásit. Detailní nabídky mohou získat vlastní podstránky až po obsahové kontrole.
- Akce /akce/ — jen potvrzené budoucí termíny, explicitní stav bez termínů; archiv jasně oddělen; validace časové zóny Europe/Prague.
- Hudba /hudba/ — album Volám Světlem, tracklist, koncertní programy Hlasem Do Kořenů a Le’HarMonja; přehrávače jen s oprávněnými zdroji.
- O mně /o-mne/ — autentický životopis Mon Akirah a její přístup, bez domýšlení faktů.
- Kontakt /kontakt/ — jednoduchá možnost napsat, ověřený kontakt, postup přihlášení; žádný falešný rezervační formulář.
- Galerie /galerie/ — tematické fotografie a videa s alt texty, původem, souhlasy a dostupnými soubory.
- Theta Healing /theta-healing/ — sekundární obsahový oddíl, bezpečná popisná formulace, bez zdravotních tvrzení.
- Archiv /archiv/ — všech 63 inventarizovaných historických URL jako jednotlivé záznamy, chronologie, zdroj, označení archivní povahy, dohledatelné přes tematické filtry a odkazy z odpovídajících živých sekcí.

## Obsahový model
Každý archivní záznam: stable source URL, original title (případně „Bez názvu“ označené jako redakční štítek), source publication date pokud existuje, imported body sanitized allowlist, topic, historical flag, media references, original source link, editorial status. Nikdy automaticky nevytvářet nová fakta, termíny, ceny nebo přesměrování.
Každé médium: source URL, SHA-256 originálu, mime, size, rights/consent state, durable host URL, origin article IDs, alt text; chybějící médium zobrazit jako explicitně nedostupné, nikoliv nahodilý obrázek.
Akce: stable id, title, ISO local date-time with explicit offset, timezone Europe/Prague, status published/draft/cancelled, venue, verified registration link, optional pricing only if approved. Archive/upcoming podle skutečného okamžiku.

## Kompozice a UX
Na mobilu jednoznačná hierarchie, žádné překrývání; hlavička s logem, viditelnou navigací nebo přístupným mobilním menu; jeden primární CTA na sekci. Zpřístupnit skip-link, viditelný focus, aria-current, správné heading hierarchy, alt texty, redukovaný pohyb. Příběh a vizuály mají sloužit orientaci, nikoliv zastírat chybějící obsah. Styl: klidná krémová základna, teplé akcenty, čitelné nadpisy a velkorysé fotografie; konečnou variantu vybrat až po srovnání existujících tří stylů a reálných médií.

## Provedeno v oddělené větvi 2027-01-01
- Přidán samostatný `/archiv/` s vyhledáváním názvů, detailním čtením původního HTML, odkazem na původní záznam a upozorněním na historickou povahu údajů.
- Veřejný snapshot 63 záznamů zůstává masterem v `site/public/archive-content.json`; SHA-256 `93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360`, 3,296,021 bajtů, 63 unikátních URL. Návštěvnický seznam používá kompaktní `archive-index.json`; celý text se načítá až po otevření záznamu z `archive-records/{id}.json`.
- Původní HTML se v prohlížeči čistí přes tag/atribut allowlist; skripty, styly, formuláře, iframe, SVG a nebezpečné protokoly se odstraňují. Obrázky se načítají lazy bez refereru. Přesná HTML sanitizace vyžaduje ještě browser bezpečnostní QA.
- Archiv je odkazovaný z úvodu i patičky. Přidán integrity test snapshotu; testovací příkaz jej zahrnuje.
- Přidán redakční tematický index se sedmi okruhy a filtrem napojeným na stabilní původní URL; test hlídá úplnost i platnost všech vazeb. Tři záznamy bez názvu mají dohledatelný redakční štítek.
- Validace časů akcí pokrývá Prague DST gap/fold, nesprávný offset a 24:00. Skip-link míří na focusovatelný main.
- Porovnání media manifestu G2.34 s privátní Drive složkou 2027-01-01: z 130 unikátních binárních souborů je v ní 48, chybí 82 (35 412 585 bajtů). Záznamy archivu si zatím načítají původní vzdálené URL; nová galerie proto zůstává bez lokálních fotek a videí.

## Technický postup a akceptace
1. Ověřit HEAD, pracovní strom, PR #3 a porovnat s Wix/Vercel recovery a případným neodeslaným 73stránkovým buildem; neztratit existující práci.
2. Obsahový inventář 63 URL a manifest 140 identit / 130 unikátních stažených binárních obrázků jsou zafixované. Privátní Drive kopie pokrývají 48/130; před tvrzením o úplné lokální migraci získat zbývajících 82 originálů a ověřit každý SHA-256.
3. Dopsat bezpečné regresní testy: timezone offset/Prague DST fold/gap, 24:00, sanitizace HTML, odkazy, archivní štítky a fallbacky médií. RED → GREEN → regrese.
4. Archivní filtr se sedmi tématy byl doplněn; zbývá obsahová kontrola vazeb mezi archivem a aktuálními živými sekcemi.
5. Cloud browser QA: mobil 375px a desktop 1280px, klávesnice, WCAG 2.1 AA, všechny hlavní cesty a 63 archivních záznamů, nízká frekvence požadavků kvůli Wix 429.
6. Zákaznický preview bez přihlášení, noindex; ověřit anonymní přístup. Produkce, DNS, Blogger, 301, merge a GitHub-hosted CI bez samostatného souhlasu neměnit.

## Otevřené rozhodovací body
Uživatel potvrdil 2027-01-01, že informace na původním webu jsou aktuální pro tuto zakázku a autorka souhlasila s použitím obsahu. Zbývá získat 82 chybějících obrazových binárek pro úplnou lokální mediální migraci (alternativně lze ponechat ověřené původní URL tam, kde zůstávají dostupné), provést technickou přejímku a určit finální produkční platformu.

## Evidence
- PR #3: feature/mon-akirah-public-site-prototype-20261220, head ef129b91fce89a5ec028d29a4d21d1101496c90e při přípravě této větve.
- Server R1534/R1535: commit 24d031cfae043c574e36257f3dd7c772d4e1c417; source-only, browser/tests NOT_RUN.
- Recovery: customer-preview-recovery/README.md, WIX-DEPLOYMENT.md a docs/audit/README-G2.34.md na audit/hlas-media-sha256-manifest-20261228.
