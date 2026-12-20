# Vizuální směry webu Mon Akirah

## Co se mění

Web má tři celistvé styly se stejnou strukturou, navigací a obsahem:

- **Jemný** zachovává původní směr: krémové pozadí, tlumenou růžovou a švestkovou.
- **Editorial** používá hlubokou inkoustovou a švestkovou, měděné akcenty, patkové nadpisy a přesnější hrany. Má podtrhnout hudbu a koncertní identitu bez dekorací, které by překážely čtení.
- **Ateliér** pracuje s lněnou bílou, šalvějovou a lesní zelenou. Zaoblení a lehce organické obrysy jsou měkké, ale střídmé.

Volba je v hlavičce dostupná na každé stránce. Uloží se v prohlížeči a zůstane při přechodu mezi podstránkami; adresy `?style=editorial` a `?style=atelier` umožňují otevřít konkrétní variantu přímo.

## Zásady použitelnosti

Vizuální rozdíly mění paletu, typografii, rádiusy a míru kontrastu, ne informační architekturu. Tím zůstávají všechny cíle známé a obsah funguje stejně ve všech variantách. Úvod hned vysvětluje, co web nabízí; navigace používá konkrétní názvy; kontakt a praktické informace jsou snadno dohledatelné. Podstránky navazují na stejnou hlavičku, nadpisy, karty a patičku.

Na mobilu se obsah skládá do jednoho sloupce a ovládání může přejít na další řádek. Text se nezmenšuje kvůli zachování desktopové kompozice. Stylový přepínač je ovladatelný klávesnicí, hlásí aktivní volbu a jeho panel nepřekrývá celý obsah.

Textové a ovládací barvy nových variant byly zvoleny s rezervou nad požadavkem WCAG 2.2 AA 4,5:1 pro běžný text. Fokus má viditelný obrys; ovládací prvky mají nejméně 40–48 px výšky. Základní kontrastní dvojice textu a tlačítek:

| Styl | Text na světlém pozadí | Hlavní tlačítko |
| --- | ---: | ---: |
| Editorial | inkoust `#2c2630` / krémová `#f6f1ec`: přibližně 13,1:1 | inkoust `#29242d` / měď `#d4af89`: přibližně 7,4:1 |
| Ateliér | lesní `#233a31` / len `#f5f5ef`: přibližně 11,2:1 | bílá `#fffdf8` / zelená `#3c6857`: přibližně 6,1:1 |

## Zdroje

- Nielsen Norman Group, [Trustworthy Design](https://www.nngroup.com/articles/trustworthy-design/): důvěru posiluje jasná organizace, srozumitelné popisky a snadno dostupný kontakt.
- Nielsen Norman Group, [About Us Page Guidelines](https://www.nngroup.com/articles/about-us-summaries/): úvodní sdělení o člověku nebo organizaci má být konkrétní a stručné.
- Nielsen Norman Group, [113 Design Guidelines for Homepage Usability](https://www.nngroup.com/articles/113-design-guidelines-homepage-usability/): homepage má rychle objasnit účel webu a nabídnout zřetelné cesty dál.
- W3C WAI, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/): kontrast, fokus, ovladatelnost a přístupná struktura.
- W3C WAI, [Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html): obsah se při šířce 320 CSS px přeuspořádá bez horizontálního posouvání.
- web.dev, [Responsive web design basics](https://web.dev/articles/responsive-web-design-basics): responzivní rozvržení reaguje na šířku, orientaci a prostor pro obsah.

Zdroje jsou vodítkem pro návrh, ne náhradou ověření konkrétního webu. Obsah zůstává faktický: stránky nepřidávají smyšlené reference, termíny, fotografie ani přehrávače. Fotografie a další média se doplní až po potvrzení podkladů a práv.
