# Předběžná obsahová kontrola Blogger URL

Stav k 20. 12. 2026. **Všech 63 URL z inventáře bylo živě načteno** (Firecrawl `maxAge: 0`); všech 63 vrátilo HTTP 200. Nešlo o změnu Bloggeru ani o publikaci obsahu.

## Co je doloženo

- Záznam [MIGRATION-CONTENT-AUDIT.csv](MIGRATION-CONTENT-AUDIT.csv) ke každé zdrojové URL ukládá pozorovaný titulek, stávající návrh cíle, HTTP status, délku extrahovaného Markdownu a počty odkazů na obrázky a YouTube. Retrieval spotřeboval 63 zahrnutých Firecrawl kreditů; nebyla použita nová placená služba.
- 56 z 63 stránek obsahuje celkem 420 surových vložených obrazových referencí (151 různých URL; počty zahrnují opakování i drobné ikony/emotikony). 13 stránek obsahuje dohromady 77 odkazů na YouTube (66 různých URL). Nejde o počet schválených fotografií ani samostatných videí a nedokládá to licenci, souhlas osob ani aktuálnost odkazů.
- 32 řádků stále nemá ani pracovní cílovou stránku (`REVIEW_REQUIRED`); 3 zdrojové položky nemají v původním exportu popisný název.
- Crawl odkazované struktury našel jen část archivních stránek; proto bylo zbývajících 27 známých URL načteno přímo z inventáře. Všechny výsledky jsou doložené, nic nebylo vynecháno.

## Zjištění, která ovlivňují migraci

- Zdroj obsahuje staré rozvrhy a termíny, například archivní koncerty z let 2014–2015 a rozvrh označený rokem 2018. Tyto údaje nelze převzít jako současnou nabídku nebo budoucí akce.
- Některé stránky popisují Theta Healing, těhotenství, věková omezení či jiné wellness a bezpečnostní podmínky. Je potřeba nové redakční posouzení; starý text se nemá automaticky kopírovat.
- Rozsáhlé stránky kalendářní historie, certifikátů, referencí a mediálních ukázek mají mnoho obrazových nebo externích odkazů. Než se něco z nich zveřejní, musí majitelka potvrdit, co zůstává relevantní a k čemu jsou práva.
- Cíl v původním CSV je pouze návrh odvozený z názvu. Ani přidělený cíl stránky není schválenou 301 mapou.

## Další kroky

1. Majitelka označí položky jako zachovat, aktualizovat, archivovat nebo odstranit a potvrdí fakta, ceny a současné kontakty.
2. U každého obrázku, reference a externí ukázky se potvrdí právo k použití a případný souhlas.
3. Teprve poté se dokončí mapa 63 starých adres na cílové cesty nebo vědomé ponechání původní adresy. Přesměrování zatím nepřidávat.
4. Před nasazením mapy vybrat produkční hostování; místní policy říká GitHub Pages, současný chráněný náhled je na Vercelu.

Všechny řádky zůstávají bez redakčního a právního schválení. Zpráva je podklad pro rozhodnutí, ne povolení k migraci nebo zveřejnění.
