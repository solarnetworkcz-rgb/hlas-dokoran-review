# Obnovení projektu Mon Akirah / Hlas Dokořán — 20. 12. 2026

> Pracovní inventura a bezpečný plán. Tento repozitář aktuálně obsahuje **zákaznickou prezentaci Studio 2.1.0**, nikoliv doložený zdrojový kód nové produkční aplikace. Dokument nepovoluje publikaci ani nahrazení stávajícího Blogger webu.

## Ověřené vstupy

- Původní web: https://hlasdokoran.blogspot.com/
- Projektová prezentační větev: https://github.com/solarnetworkcz-rgb/hlas-dokoran-review
- README popisuje publikaci prezentace přes GitHub Pages; skutečná dostupnost této prezentace dosud nepotvrzena.
- V připojeném Vercel účtu nebyl při hledání názvu „hlas“/„dokoran“ nalezen odpovídající projekt.
- Původní web je postaven na Bloggeru; přímý přístup k jeho administraci zatím nepotvrzen.

## Inventura informační architektury (ověřeno z veřejného webu)

1. Úvod / přivítání
2. O mně, certifikáty, reference, rozhovory a videa
3. Individuální práce hlasem, rozvrhy, podmínky výuky
4. Skupinové hlasové dílny (Hlas Dokořán, Kruh Znění), přednášky
5. Koncerty Mon Akirah a Le´HarMonja, další hudební programy
6. Album „Volám Světlem“
7. Theta Healing — informace, kurzy, individuální termíny
8. Kalendář akcí: přehled, podrobnosti a historie
9. Fotogalerie
10. Kontakt, storno a další provozní informace

### Kritický provozní požadavek

Původní stránka KONTAKT výslovně stanoví, že přihlášení probíhá e-mailem a případná záloha se platí až po potvrzení volného místa. Nový formulář nesmí bez schválení měnit tento proces ani automaticky inkasovat platby.

## Předběžná cílová struktura

- / — úvodní stránka
- /o-mne — profil, poslání, reference
- /prace-s-hlasem — individuální lekce a dílny
- /akce — spravovatelný kalendář s archivem
- /theta-healing — informace a nabídka
- /hudba — koncerty, album, ukázky podle práv
- /galerie — vybraná média
- /kontakt — jednoduchá přihláška / dotaz, včetně informačního textu o potvrzení

Adresy jsou návrh; konečné URL a přesměrování musí vycházet z kompletní inventury starých stránek.

## Technická strategie a otevřené volby

- GitHub = kanonický zdroj, oddělené větve a draft PR.
- Vercel = testovací náhledy; produkční nasazení pouze po schválení.
- Preferovaný kandidát: Astro + lehký editovatelný CMS pro obsah a akce; Next.js pouze pokud budou potřebné aplikační funkce.
- WordPress je alternativa redakčního systému, nikoliv automaticky další souběžný backend.
- Připravit automatické testy: build, procházení URL, interní odkazy, klávesnice, mobilní layout, metadata, základní přístupnost, formulář bez odeslání do živé služby.
- Zachovat původní Blogger beze změn během vývoje.

## Nezbytné kontroly před migrací

- Export / inventura Blogger stránek, příspěvků, médií a původních URL.
- Ověřit práva k fotografiím, textům, zvukovým nahrávkám, videím a coverům.
- Ověřit kanonickou doménu HlasDokoran.cz a vlastnictví DNS — nic nepřesměrovávat před schválením.
- Zjistit redakční role, aktuální sazby a kapacity; archivní termíny nezobrazovat jako budoucí.
- Oddělit veřejný obsah od soukromých údajů návštěvníků. Přihlášky minimalizovat a chránit proti spamu.
- Potvrdit aktuální termíny a kontakty s provozovatelkou před ostrým zveřejněním.

## Fáze

1. **Audit:** úplný katalog původních URL, typů obsahu, obrázků a přesměrování.
2. **Design:** návrh desktopu/mobilu, typografie, galerie, schválení vizuálního směru.
3. **Implementace:** obsahový model, stránky, kalendář, bezpečná kontaktní cesta.
4. **Kvalifikace:** Playwright, build/links, přístupnost, výkon, SEO, případně redakční testy.
5. **Převzetí:** schválení obsahu, záloha, DNS plán, rollback, produkční publikace až po výslovném souhlasu.

## Stav k 20. 12. 2026

- Inventura je **předběžná**, nikoli úplný export Bloggeru.
- Nový web nebyl nasazen a původní nebyl modifikován.
- Žádný nový CMS ani hosting nebyl tímto dokumentem zvolen či aktivován.
