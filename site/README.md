# Mon Akirah / Hlas Dokořán

Astro + TypeScript webová aplikace v této podsložce. Jde o chráněný pracovní náhled s `noindex,nofollow`; původní web v kořenovém adresáři, Blogger ani DNS se nemění.

## Spuštění a kontroly

Požadavky: Node.js 22.23.4 nebo novější.

```sh
npm ci
npm run check
npm test
npm run build
npm run dev
```

Build vytvoří statické stránky v `dist/`. Repo-level prohlížečové kontroly jsou v `../scripts/site_smoke.py` a `../scripts/site_a11y.py`; používají systémové Chromium a testovací server na portu 8766. Vercel projekt `hlas-dokoran-preview` má root `site/`; automatické deploymenty z `main` jsou vypnuté a feature větev vytváří chráněný preview.

## Obsah

- Texty, navigace, zdroje, nabídky hlasových služeb, hudební programy a tracklist alba jsou v `src/content/site.ts`.
- Akce jsou v `../prototype/content/events.json`, jediném zdroji kalendáře pro zachovaný HTML prototyp i tuto aplikaci. Budoucí veřejné termíny musí mít potvrzený stav `published`; starší termíny se zobrazují jen v archivu.
- Ceny, místa, rozvrhy a kapacity nepřebírejte ze starších stránek bez potvrzení pořadatelkou. Případnou zálohu lze platit až po potvrzení volného místa.
- Fotografie, nahrávky a video nepřidávejte, dokud nejsou ověřena práva a souhlasy. Tracklist je textový; skutečný přehrávač či obal alba čeká na podklady.
- Kontaktní e-mail je převzat z veřejného původního webu a musí se před produkční publikací znovu potvrdit. Přihláška na akci e-mailem uvádí název akce, jméno, e-mail a telefon.
- Theta Healing je popisován bez zdravotních tvrzení a jako služba mimo zdravotní péči.

## Vizuál a předání

Úvod navazuje na Figma koncept: krémový základ, tlumený růžový panel, švestkový text, jednoduchá zvuková značka a dvě úrovně tlačítek. Vnitřní stránky používají stejný rytmus, navigaci a přirozené výšky textu. Hlavní navigace má pět prioritních cest; patička odkazuje na všech osm obsahových stránek.

V hlavičce lze přepnout mezi styly **Jemný**, **Editorial** a **Ateliér**. Výchozí zůstává původní Figma směr; volba druhého nebo třetího stylu se uloží v prohlížeči a platí i na dalších stránkách. Barvy a typografie jsou definované přes sdílené CSS proměnné, takže všechny varianty zachovávají stejné rozvržení a kontrastní chování. Vysvětlení směrů a použité veřejné zdroje jsou v `../docs/DESIGN-DIRECTIONS.md`.

Aktivní větev je `feat/mon-akirah-public-site-prototype-20261220`, změny se předkládají přes draft PR #3. `noindex,nofollow` odstraňte až po redakční přejímce; do té doby potvrďte texty, kontakt, aktuální nabídku a případná média. Produkční nasazení ani merge nejsou součástí tohoto workflow.
