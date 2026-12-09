# Na kontrolu pred spustením webu

Tento zoznam vygeneroval skript z katalógu. Údaje opravujte priamo v `src/content/works/<id>.md` (hlavička medzi `---`).

## 1. Chýbajúce alebo neisté bibliografické údaje
- `budmericka-inspiracia` – Monografia Poctivá obec Budmerická ako inšpirácia k spracovaniu dejín Bystrických obcí na Kysuciach v 18. a 19. storočí (2025): **rok vydania (Historický zborník roč. 35)**
- `bystricka-dolina-v-dobe-karola-brancika` – Bystrická dolina v dobe Karola Brančíka (2024): **ISBN, počet strán**
- `haydin-bystricka-dolina` – Imre Haydin: O Bystrickej doline (preklad a edícia) (2022): **vyšlo v monografii Stará Bystrica?**
- `knm-na-prahu-modernej-doby` – Kysucké Nové Mesto na prahu modernej doby (2023): **vyšlo v monografii mesta KNM? (zmluva 2022)**
- `oskerda` – Oškerda v 18. a prvej polovici 19. storočia – zabudnutá enkláva Tepličianskeho panstva (2024): **strany v zborníku**

## 2. Rok vydania nie je v zozname publikácií uvedený (odhadnutý podľa ročníka periodika alebo poradia)
- `cadca-horuce-uzemie` – Čadcu založili na „horúcom území“ (2017)
- `cadcianske-myto` – Čadčianske mýto v časoch feudalizmu (2025)
- `knm-vysady-1325` – Mestské výsady už od roku 1325: Kysucké Nové Mesto sa hrdí viacerými prvenstvami na Kysuciach (2017)
- `krasno-archivne-dokumenty` – Krásno nad Kysucou vo svetle vybraných archívnych dokumentov (2024)
- `krasno-najstarsie` – Krásno nad Kysucou je na horných Kysuciach najstaršie (2017)
- `liehovarnictvo-hz` – Liehovarníctvo na Slovensku so zreteľom na Kysuce do polovice 19. storočia (2021)
- `liehovarnictvo-zkm` – Liehovarníctvo na území Kysúc do polovice 19. storočia (2020)
- `nb-380-vyrocie` – Tristoosemdesiate výročie založenia Novej Bystrice (2022)
- `rozhovor-mojekysuce-1` – Kysucký historik Marián Liščák: Zabudnuté lokálne dejiny treba dať do povedomia (rozhovor) (2021)
- `rozhovor-mojekysuce-2` – Rozprávanie o histórii s Mariánom Liščákom (2. časť rozhovoru) (2021)
- `salajka-filip` – Keď Filip na Bystriciach salajku pálil (2025)
- `uradnici-strecno` – Úradníci panstva Strečno v zrkadle zamestnaneckých súpisov z konca 18. a prvej polovice 19. storočia (2020)
- `zvony-proti-burke` – Prečo naši dedovia zvonili proti búrke (2024)

Po overení zmeňte `yearUncertain: true` na `false` (prípadne opravte `year`).

## 3. Rukopisy – na webe sa NEZOBRAZUJÚ (`status: manuscript`)
Ide o texty, ktoré som našiel v priečinkoch, ale v zozname publikačnej činnosti 2026 nie sú ako vydané. Ak niektorý vyšiel, doplňte citáciu a zmeňte stav na `published`.
- `fragmenty-knm-18` – Fragmenty z dejín Kysuckého Nového Mesta v prvej polovici 18. storočia (2022)
- `haydin-bystricka-dolina` – Imre Haydin: O Bystrickej doline (preklad a edícia) (2022)
- `knm-na-prahu-modernej-doby` – Kysucké Nové Mesto na prahu modernej doby (2023)
- `skrizelne-pozar-1786` – Keď horel majer v Skríželnom (výsluch svedkov z roku 1786) (2024)
- `spory-o-racu` – Spory o vrch Rača (2022)
- `wallachian-pastoralism` – From Mobile Pastoralism to Sedentary Pastoralism? Wallachian Settlement and the Transformation of the Pastoral Economy in the Kysuce Region from the 16th to the 18th Century (2026)

## 4. V tlači – zobrazujú sa so štítkom „v tlači“ (bez plného textu)
- `fenomen-zbojnictva` – Fenomén zbojníctva v oblasti Kysúc v 17. a 18. storočí (2026)
- `kuruci-1680` – Keď kuruci Kysuce plienili, alebo zabudnutá etapa vojenských dejín Kysúc (2026)
- `povazsky-list-2` – Považský list ako zdroj zásadných informácií k dejinám Kysúc (2. časť) (2026)
- `uhorcik-studia` – Všetkým známy a predsa nepoznaný príbeh Tomáša Uhorčíka (2026)
- `varin-1770-1848` – Varín v rokoch 1770 – 1848; Remeslá a cechy vo Varíne (2026)
- `zo-zivota-bd-1900` – Zo života Bystrickej doliny koncom 19. a začiatkom 20. storočia (2026)

## 5. Autorské práva (plné texty na webe a Zenodo)
Plný text je zatiaľ zverejnený len pri 11 populárnych článkoch (`fullText: true`), ktoré vyšli na Mojekysuce.sk, v Kysuckom múzejníku, Novobystrickom hlásniku a pod. Štúdie, kapitoly a knihy majú len abstrakt + citáciu.

Pred spustením overte:
- **Zamestnanecké dielo** – časť textov ste písali ako zamestnanec Kysuckého múzea (podpis „Kysucké múzeum“, Kysucký múzejník). Podľa autorského zákona môže majetkové práva k zamestnaneckému dielu vykonávať zamestnávateľ. Stačí krátky písomný súhlas múzea so zverejnením na osobnom webe a Zenodo.
- **Mojekysuce.sk** – overte, či ste redakcii neposkytli výhradnú licenciu.
- Ak práva k niektorému textu nemáte, nastavte v jeho súbore `fullText: false` – zostane abstrakt a citácia.
- Zenodo koncepty (`exports/zenodo/*.json`) majú licenciu CC BY 4.0; alternatíva `cc-by-nc-nd-4.0` je uvedená v poli `_kontrola` (pred nahraním ho zmažte).

## 6. Ďalšie poznámky
- Súradnice obcí na mape sú približné (stred obce, ±1 km), upraviť ich možno v `src/data/places.json`.
- `kuricovci` – plný text je z novšej verzie rukopisu („Ján a Jozef Kuricovci – zabudnutí sochári“), citácia je z Novobystrického hlásnika 2012 („… zabudnutí umelci“). Ak sa verzie líšia, uveďte to v poli `note`.
- Abstrakty štúdií som napísal z vašich rukopisov – prečítajte ich, prosím, a opravte formulácie (`abstract`, `abstractEn`, `keywords`, `keywordsEn`).
- Kontakt (e-mail), ORCID a presný odkaz na Academia.edu doplňte v `src/site.config.ts`.
