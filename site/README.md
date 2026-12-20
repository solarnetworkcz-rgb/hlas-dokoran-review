# Mon Akirah / Hlas Dokořán

Astro + TypeScript webová aplikace v této podsložce. Je připravena pouze jako pracovní náhled: stránky mají noindex,nofollow, neobsahují měření návštěvnosti ani formulář a nepřepisují původní web v kořenovém adresáři.

## Spuštění a kontrola

Požadavky: Node.js 22.23.4 nebo novější.

Spusťte npm ci, npm run check, npm run build a npm run dev.

Build vytvoří statický web v dist/. Vercel projekt má používat tuto složku jako root projektu. Vercel konfigurace blokuje automatické deploye z main; preview se vytváří z feature větve.

## Úprava obsahu

- Texty, navigace, odkazy ke zdrojům a karty hlasových služeb jsou v src/content/site.ts.
- Akce jsou v ../prototype/content/events.json. Toto je jediný zdroj kalendáře pro zachovaný HTML prototyp i tuto aplikaci.
- Veřejně se zobrazí jen validní záznamy se stavem published. Budoucí akce jsou oddělené od archivu. Termíny, cenu, místo ani kapacitu nedoplňujte bez potvrzení pořadatelkou.
- Fotografie, zvuk a video zůstávají mimo web, dokud nejsou ověřena práva a souhlasy.
- Kontaktní e-mail je převzat z veřejného původního webu. Před případnou produkční publikací ověřte jeho aktuálnost.

## Obsah a návrat

Vizuální směr vychází z Figma souboru Mon Akirah: krémové pozadí, růžově šedý hero panel, tmavě švestkový text, Inter/system sans serif, výrazné CTA a vzdušné rozložení. Figma zatím obsahuje jen desktop landing page; vnitřní stránky používají stejný vizuální systém.

Zdrojem je větev feat/mon-akirah-public-site-prototype-20261220 a draft PR #3. Návrat změn se provádí přes větev a PR; neměňte main, původní root index.html, Blogger ani DNS. Před produkčním zveřejněním je nutné převzít texty, kontakt a média s provozovatelkou a odstranit noindex až po výslovné přejímce.
