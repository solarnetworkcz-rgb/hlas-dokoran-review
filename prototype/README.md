# Mon Akirah — prototyp veřejného webu

Tato složka obsahuje **první funkční statický prototyp** budoucího webu Hlas Dokořán. Není to schválený produkční web. Původní zákaznická prezentace v kořeni repozitáře zůstává beze změny.

Nová Astro aplikace pro další vývoj a Vercel preview je v site/. Prototyp zůstává zachovaný a jeho content/events.json je jediným zdrojem kalendáře pro obě verze.

## Spuštění a kontrola

Spusťte statický HTTP server z kořene repozitáře (`python3 -m http.server 8765`) a otevřete `/prototype/`. Přímé otevření přes `file://` nezpřístupní JSON katalog akcí.

Web je HTML/CSS s jedním malým lokálním skriptem pro zobrazení editovatelného JSON katalogu akcí. Nevyužívá cookies, tracking, externí CSS ani build systém.

## Funkce první verze

- Responzivní navigace a sekce pro profil, hlasové dílny, hudbu, Theta Healing, akce a kontakt.
- Odkazy na konkrétní existující stránky původního Bloggeru; nedochází ke ztrátě ověřeného obsahu.
- Původní postup přihlášení e-mailem a **záloha až po potvrzení volného místa**.
- Kalendář výslovně neoznačuje starší akce za budoucí.
- `content/events.json` je redakční zdroj akcí; schéma je v `content/events.schema.json`. Každá položka vyžaduje `id`, název, ISO 8601 datum včetně časového offsetu, timezone `Europe/Prague` a stav `draft`, `published` nebo `cancelled`. Veřejně se zobrazují pouze publikované položky; budoucí akce jsou chronologicky, minulé v archivu. `detailsUrl` smí být pouze HTTPS. Zatím je seznam prázdný, protože nemáme ověřené termíny.
- Základy přístupnosti: přeskočení na obsah, logická hierarchie nadpisů, viditelný focus, ovládání klávesnicí, omezení animace, responzivní rozložení.
- `noindex,nofollow` chrání nehotový prototyp před indexací vyhledávači.

## Kritické omezení

- Návrh využívá pouze abstraktní CSS motiv; nejsou automaticky přebírány fotografie ani audio bez ověření práv.
- Marketingové texty nejsou klientem schválené.
- E-mail byl převzat z veřejně dostupné kontaktní stránky, je třeba ověřit jeho aktuálnost.
- Neexistuje zde přihláškový backend, správce obsahu ani automatický kalendář.
- Před publikací nutno provést ruční a automatické testy v reálném prohlížeči na desktopu i telefonu, ověřit kontakt, metadata a souhlas vlastníka.

## Navazující implementační úkoly

1. Převzít a zmapovat všechny původní URL, obsah a média; vypracovat mapování přesměrování.
2. Sladit implementaci s Figmou a schválit fotografie, texty a vizuální identitu.
3. Připravit editovatelný kalendář s ověřenými budoucími termíny a archivem.
4. Pokračovat v Astro aplikaci v site/; redakční obsah je uložen v souborech Git a nevyžaduje externí CMS.
5. Rozšířit Playwright/axe pokrytí, obsahové testy a SEO po schválení webu; dosavadní smoke a Lighthouse výsledky jsou uvedeny v `docs/CODEX-STATUS.md`.
6. Vytvořit pouze izolované Vercel preview z feature větve. Původní Blogger ponechat nezměněný.

## Zdroje

- https://hlasdokoran.blogspot.com/
- https://hlasdokoran.blogspot.com/p/blog-page_97.html
- https://hlasdokoran.blogspot.com/p/blog-page_12.html
- https://hlasdokoran.blogspot.com/p/blog-page_84.html
