# DOT – Hlas Dokořán: dokončení webu, CircleCI a zákaznický náhled

**Priorita P0.** Repo `solarnetworkcz-rgb/hlas-dokoran-review`, draft [PR #5](https://github.com/solarnetworkcz-rgb/hlas-dokoran-review/pull/5), větev `feat/hlas-information-architecture-date-validation-20270101`. Poslední doložený HEAD před předáním: `35dcd7b8c98802f9781b2e40b75ce2fa6dba38e1`. Před prací ověř aktuální repo, HEAD, pracovní strom, AGENTS/policy a oprávnění.

## Výsledek, který máš dodat

1. **Rozběhni CircleCI.** Pipeline #113–#115 hlásily `No configuration was found`. `.circleci/config.yml` je ve vývojové větvi, nikoli ve výchozí `main`. Zjisti skutečný Config Source, VCS integraci, branch/SHA a oprávnění; oprav příčinu bez přepisování produkčního main. Spusť skutečný externí workflow: `npm ci`, `npm test`, `npm run check`, `npm run build`, kontrola generovaných tras. Dolož URL běhu, přesný SHA, prostředí a logy.
2. **Nouzový postup, pokud CircleCI zůstane blokovaný.** Po nejvýše 30 minutách aktivní diagnostiky přejdi na dostupné **schválené externí cloudové CI** (přednostně GitLab CI nebo Bitbucket Pipelines) se stejnými kontrolami nad stejným SHA. Nejprve ověř oprávnění, runner a izolaci. Nevyžaduj nové široké OAuth scope ani placený účet bez souhlasu. **Nepoužívej GitHub-hosted CI, desktop, laptop ani vlastní server jako náhradu externího CI.** Výsledek alternativního CI nevydávej za CircleCI PASS. Pokud není dostupný žádný schválený runner, eviduj `BLOCKED` a pokračuj na nezávislé práci.
3. **Bezpečnost.** Prošetři čtyři dříve hlášené high npm advisories, oprav minimální kompatibilní změnou, zopakuj testy a audit. Žádné slepé `npm audit fix --force`.
4. **Obsah a média.** Zachovej původní texty a všech 63 archivních záznamů. Ověř inventář 130 obrázků (48 dříve obnovených, 82 chybějících), původní Blogger, alba a dostupné zálohy. Obnov všechna dohledatelná oprávněně použitelná média, rozšiř galerii (dříve 12 fotografií), ověř odkazy a provenance; nevymýšlej chybějící obsah.
5. **QA a veřejný náhled.** Prověř všechny stránky, mobil/desktop, přístupnost, kontakty, termíny Europe/Prague, 404, bezpečnost archivního HTML a vyloučení neveřejných souborů z buildu. Zprovozni stabilní zákaznický náhled **bez přihlášení**, oddělený od produkce, s `noindex`; preferuj stávající Vercel `hlas-dokoran-preview`. Pokud CI není hotové, případný bezpečný pracovní náhled jasně označ `PREVIEW – EXTERNAL CI PENDING` a neprohlašuj jej za release.

## Bezpečnostní a release hranice

Nespouštěj nedůvěryhodný kód na self-hosted strojích. Neměň produkční DNS, původní Blogger, produkční web, oprávnění ani placené služby bez potřebného souhlasu. PR nech draft do splnění kritérií. Ukládej auditovatelné commity a evidenci na GitHub; nemerguj ani nenasazuj produkci automaticky.

## Předání výsledku

Vrať **GitHub HEAD/PR, CircleCI nebo alternativní CI URL a SHA, testy a logy, bezpečnostní audit, počet obnovených/chybějících médií, QA výsledky, stabilní preview URL, zbývající blokátory a další krok**. `DONE` / `RELEASE READY` jen po skutečném ověření. Při externím blokátoru dokonči ostatní bezpečně proveditelné části a eskaluj jediný konkrétní požadavek.
