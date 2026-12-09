# -*- coding: utf-8 -*-
"""Kurátorovaný katalóg diel – zdroj pravdy pre web, BibTeX a Zenodo.
Témy:  hosp, cirk, soc, slachta, doprava, vojny, pravo, pramene
Obdobia: p17, p18, p1800 (1800–1848), p1848 (1848–1918), p1918 (po 1918)
Typy:  kniha, studia, kapitola, clanok, edicia, video, ina
Stav:  published | inpress | manuscript
ed = indexy do raw.json (prvý = hlavné vydanie, ďalšie = ďalšie vydania/pretlače)
"""

W = []
def w(id, title, year, type, themes, periods, places, ed=(), **kw):
    d = dict(id=id, title=title, year=year, type=type, themes=themes, periods=periods,
             places=places, ed=list(ed))
    d.update(kw)
    W.append(d)

# ---------------- KNIHY ----------------
w('deti-bystric', 'Deti Bystríc – Spoločenské pomery v Starej a Novej Bystrici i okolitých dedinách v prvej polovici 19. storočia',
  2013, 'kniha', ['soc', 'slachta'], ['p1800'], ['stara-bystrica', 'nova-bystrica', 'bystricka-dolina'], [0],
  titleEn='Children of the Bystricas: Social Conditions in Stará and Nová Bystrica and Neighbouring Villages in the First Half of the 19th Century',
  publisher='Spolok Slovákov v Poľsku', address='Kraków', isbn='978-83-7490-548-0', pagesTotal=269, featured=True)
w('pat-panstiev', 'Päť panstiev – Vybrané aspekty hospodárskeho života na panstvách Žilinského slúžnovského obvodu Trenčianskej stolice od konca 18. do polovice 19. storočia',
  2016, 'kniha', ['hosp', 'slachta'], ['p18', 'p1800'], ['kysuce', 'strecno', 'teplicka', 'budatin', 'zilina'], [1],
  titleEn='Five Estates: Selected Aspects of Economic Life on the Estates of the Žilina District of Trencsén County from the Late 18th to the Mid-19th Century',
  publisher='Kysucké múzeum v Čadci', address='Čadca', isbn='978-80-89751-12-9', pagesTotal=412, featured=True)
w('bystricka-dolina-turisticky-skvost', 'Bystrická dolina: turistický skvost Kysúc', 2017, 'kniha', ['pramene'], ['p1918'],
  ['bystricka-dolina'], [2], authors=['Liščák, Marián', 'Podmanický, Ján'],
  titleEn='The Bystrica Valley: A Tourist Gem of Kysuce', publisher='Slovakia Art Plus', address='Stará Bystrica', isbn='978-80-972305-1-7', pagesTotal=162)
w('cadca-a-okolite-obce', 'Čadca a okolité obce v správe panstva Strečno od konca 18. do polovice 19. storočia', 2018, 'kniha',
  ['slachta', 'hosp', 'soc'], ['p18', 'p1800'], ['cadca', 'rakova', 'stazkov', 'zakopcie', 'svrcinovec', 'skalite', 'strecno'], [3],
  titleEn='Čadca and Surrounding Villages under the Administration of the Strečno Estate from the Late 18th to the Mid-19th Century',
  publisher='Kysucké múzeum v Čadci', address='Čadca', isbn='978-80-88708-62-9', pagesTotal=280, featured=True)
w('prenesene-kysuce', 'Prenesené Kysuce – pôvodný zámer výstavby Múzea kysuckej dediny vo Vychylovke', 2021, 'kniha',
  ['pramene'], ['p1918'], ['vychylovka', 'nova-bystrica'], [4], authors=['Liščák, Marián', 'Janík, Mário'],
  titleEn='Kysuce Transplanted: The Original Plan for the Museum of the Kysuce Village in Vychylovka',
  publisher='Kysucké múzeum v Čadci', address='Čadca', isbn='978-80-89751-30-3', pagesTotal=255)
w('bystricka-dolina-v-dobe-karola-brancika', 'Bystrická dolina v dobe Karola Brančíka', 2023, 'kniha',
  ['cirk', 'soc', 'hosp'], ['p1848'], ['bystricka-dolina', 'stara-bystrica', 'nova-bystrica', 'zborov', 'klubina'],
  authors=['Judák, Viliam', 'Liščák, Marián'], status='published', needsCheck='vydavateľ, ISBN, počet strán',
  titleEn='The Bystrica Valley in the Time of Karol Brančík', textFile='Bystrická dolina na konci 19. storočia - finálna verzia 2023', featured=True)
w('strateni-v-case', 'Stratení v čase – Príbeh židovskej komunity v Bystrickej doline a priblíženie židovských komunít v obciach Vysoká nad Kysucou a okolí obce Řeka',
  2023, 'kniha', ['soc'], ['p18', 'p1800', 'p1848', 'p1918'], ['bystricka-dolina', 'stara-bystrica', 'nova-bystrica', 'vysoka'],
  status='published', needsCheck='vydavateľ (MAGMA?), ISBN, rok', publisher='MAGMA',
  titleEn='Lost in Time: The Story of the Jewish Community in the Bystrica Valley', textFile='Stratení v čase', featured=True)
w('stopy-nedavnej-minulosti', 'Stopy nedávnej minulosti – Fragmenty z pamäti obyvateľov Bystrickej doliny', 2015, 'kniha',
  ['soc', 'pramene'], ['p1918'], ['bystricka-dolina'], [153], role='editor',
  titleEn='Traces of the Recent Past: Fragments from the Memory of the Inhabitants of the Bystrica Valley',
  publisher='Spolok priateľov Bystrickej doliny', address='Nová Bystrica', isbn='978-80-972083-0-1', pagesTotal=154)
w('slovensky-orloj', 'Slovenský orloj v Starej Bystrici', 2016, 'kniha', ['doprava', 'cirk'], ['p1918'], ['stara-bystrica'], [154],
  authors=['Podmanický, Ján', 'Liščák, Marián'], titleEn='The Slovak Astronomical Clock in Stará Bystrica',
  publisher='Slovakia Art Plus', address='Stará Bystrica', isbn='978-80-972225-1-2', pagesTotal=35)

# ---------------- KAPITOLY ----------------
w('vystahovalectvo-usa-vychodne-kysuce', 'Vysťahovalectvo do USA z oblasti východných Kysúc v období prvej štvrtiny 20. storočia', 2012, 'kapitola',
  ['soc'], ['p1848', 'p1918'], ['kysuce', 'nova-bystrica', 'stara-bystrica'], [5],
  titleEn='Emigration to the USA from Eastern Kysuce in the First Quarter of the 20th Century')
w('staskov-1770-1918', 'Dejiny obce v rokoch 1770 – 1918 (Staškov)', 2014, 'kapitola', ['slachta', 'soc'], ['p18', 'p1800', 'p1848'], ['stazkov'], [6],
  titleEn='History of the Village 1770–1918 (Staškov)')
w('vysoka-1770-1918', 'Obec v rokoch 1770 – 1918 (Vysoká nad Kysucou)', 2014, 'kapitola', ['slachta', 'soc'], ['p18', 'p1800', 'p1848'], ['vysoka'], [7],
  titleEn='The Village 1770–1918 (Vysoká nad Kysucou)')
w('budatin-vlastnicke-vztahy', 'Vývoj vlastníckych vzťahov po roku 1798', 2017, 'kapitola', ['slachta'], ['p1800', 'p1848'], ['budatin'], [8],
  authors=['Liščák, Marián', 'Janura, Tomáš', 'Jurecký, Michal'], titleEn='Development of Ownership Relations after 1798 (Budatín Castle)')
w('budatin-hrad-1798-1907', 'Vývoj hradu a jeho okolia v rokoch 1798 – 1907', 2017, 'kapitola', ['slachta'], ['p1800', 'p1848'], ['budatin'], [9],
  authors=['Liščák, Marián', 'Janura, Tomáš', 'Šimkovič, Michal', 'Kicková, Květa'], titleEn='Development of the Castle and Its Surroundings 1798–1907')
w('bitka-pri-budatine', 'Bitka pri Budatíne', 2017, 'kapitola', ['vojny'], ['p1848'], ['budatin'], [10],
  authors=['Liščák, Marián', 'Janura, Tomáš'], titleEn='The Battle of Budatín (1848)')
w('budatinske-panstvo-1798-1918', 'Budatínske panstvo 1798 – 1918', 2017, 'kapitola', ['slachta', 'hosp'], ['p1800', 'p1848'], ['budatin', 'kysucke-nove-mesto'], [11],
  titleEn='The Budatín Estate 1798–1918')
w('svrcinovec-tereziánske-reformy', 'Svrčinovec a tereziánske reformy', 2018, 'kapitola', ['slachta'], ['p18'], ['svrcinovec'], [12],
  titleEn='Svrčinovec and the Theresian Reforms')
w('svrcinovec-dlhe-19-storocie', 'Svrčinovec v „dlhom“ 19. storočí I.: História obce v rokoch 1780 – 1850', 2018, 'kapitola',
  ['slachta', 'soc'], ['p18', 'p1800'], ['svrcinovec'], [13], authors=['Liščák, Marián', 'Adamčík, Tomáš'],
  titleEn='Svrčinovec in the “Long” 19th Century I: The Village 1780–1850')
w('svrcinovec-vystahovalectvo', 'Vysťahovalectvo (Svrčinovec)', 2018, 'kapitola', ['soc'], ['p1848', 'p1918'], ['svrcinovec'], [14],
  authors=['Liščák, Marián', 'Juhász, Gábor', 'Turóci, Martin'], titleEn='Emigration (Svrčinovec)')
w('panstvo-teplicka-1770-1918', 'Vývoj panstva Teplička 1770 – 1918', 2018, 'kapitola', ['slachta', 'hosp'], ['p18', 'p1800', 'p1848'], ['teplicka'], [15],
  titleEn='The Teplička Estate 1770–1918')
w('teplicka-osobnosti', 'Osobnosti obce (Teplička nad Váhom)', 2018, 'kapitola', ['slachta'], ['p18', 'p1800', 'p1848'], ['teplicka'], [16],
  titleEn='Notable Personalities of the Village (Teplička nad Váhom)')
w('rakova-1770-1918', 'Dejiny obce Raková 1770 – 1918', 2019, 'kapitola', ['slachta', 'soc'], ['p18', 'p1800', 'p1848'], ['rakova'], [17],
  titleEn='History of the Village of Raková 1770–1918', textFile='Raková na prahu modernej doby', textNote='rukopis „Obec Raková na prahu modernej doby“')
w('strecno-bosniakova', 'Strečnianske panstvo v dobe Žofie Bosniakovej', 2019, 'kapitola', ['slachta'], ['p17'], ['strecno'], [18],
  titleEn='The Strečno Estate in the Time of Žofia Bosniaková')
w('dejiny-zdravotnictva', 'Dejiny zdravotníctva na Kysuciach do roku 1918', 2019, 'kapitola', ['soc'], ['p18', 'p1800', 'p1848'], ['kysuce', 'cadca', 'kysucke-nove-mesto'], [19],
  titleEn='History of Health Care in Kysuce up to 1918', textFile='Dejiny zdravotníctva na Kysuciach')
w('krcma', 'Krčma a jej miesto v živote poddaného v regióne Kysúc na konci feudalizmu', 2021, 'kapitola', ['hosp', 'soc'], ['p18', 'p1800'], ['kysuce'], [20],
  titleEn='The Tavern and Its Place in the Life of the Serf in the Kysuce Region at the End of Feudalism',
  textFile='Krčma a jej miesto v živote podanného v regióne Kysúc na konci feudalizmu', featured=True)
w('cadca-18-19-storocie', 'Čadca v 18. storočí a prvej polovici 19. storočia', 2022, 'kapitola', ['slachta', 'hosp', 'soc'], ['p18', 'p1800'], ['cadca'], [21],
  titleEn='Čadca in the 18th Century and the First Half of the 19th Century')
w('vystavba-mkd', 'Výstavba Múzea kysuckej dediny', 2022, 'kapitola', ['pramene'], ['p1918'], ['vychylovka'], [22],
  titleEn='Building the Museum of the Kysuce Village')
w('klubina-1648-1914', 'Klubina v rokoch 1648 – 1914', 2026, 'kapitola', ['slachta', 'soc'], ['p17', 'p18', 'p1800', 'p1848'], ['klubina'],
  status='inpress', container='TURÓCI, Martin (ed.): Korene, ktoré nás spájajú (monografia obce Klubina)', titleEn='Klubina 1648–1914')
w('klubina-konuchova', 'Spomienky pani Koňuchovej z Klubiny', 2026, 'kapitola', ['soc', 'pramene'], ['p1918'], ['klubina'],
  status='inpress', container='TURÓCI, Martin (ed.): Korene, ktoré nás spájajú (monografia obce Klubina)', titleEn='Recollections of Mrs Koňuchová of Klubina')
w('varin-1770-1848', 'Varín v rokoch 1770 – 1848', 2026, 'kapitola', ['slachta', 'soc', 'hosp'], ['p18', 'p1800'], ['varin'],
  status='manuscript', container='Monografia obce Varín (v príprave)', titleEn='Varín 1770–1848')
w('knm-na-prahu-modernej-doby', 'Kysucké Nové Mesto na prahu modernej doby', 2023, 'kapitola', ['slachta', 'hosp', 'soc'], ['p18', 'p1800'],
  ['kysucke-nove-mesto'], status='manuscript', needsCheck='vyšlo v monografii mesta KNM? (zmluva 2022)',
  titleEn='Kysucké Nové Mesto on the Threshold of the Modern Era', textFile='Marián - Kysucké Nové Mesto')
w('oskerda', 'Oškerda v 18. a prvej polovici 19. storočia – zabudnutá enkláva Tepličianskeho panstva', 2023, 'kapitola',
  ['slachta'], ['p18', 'p1800'], ['oskerda', 'kysucke-nove-mesto'], status='manuscript', needsCheck='kde vyšlo (blok IV – monografia KNM?)',
  titleEn='Oškerda in the 18th and First Half of the 19th Century: A Forgotten Enclave of the Teplička Estate', textFile='Oškerda')

# ---------------- ŠTÚDIE ----------------
w('forum-vicecomitis', 'Obraz života poddaného na Kysuciach v zrkadle záznamov mobilného súdneho orgánu Forum Vicecomitis v druhej polovici 18. storočia',
  2013, 'studia', ['pravo', 'soc'], ['p18'], ['kysuce'], [23],
  titleEn='The Life of the Serf in Kysuce as Reflected in the Records of the Mobile Court Forum Vicecomitis in the Second Half of the 18th Century')
w('vystahovalectvo-juhovychodne-uhorsko', 'Vysťahovalectvo z Kysúc do juhovýchodného Uhorska v rokoch 1834 – 1835', 2014, 'studia', ['soc'], ['p1800'], ['kysuce'], [24],
  titleEn='Emigration from Kysuce to South-Eastern Hungary in 1834–1835',
  textFile='Vysťahovalectvo z Kysúc do južného Uhorska v rokoch 1834-1835')
w('archivne-pramene-wies-zaginiona', 'Archívne pramene dôležité pre výskum neznámych dejín kysuckých dedín na konci feudalizmu', 2014, 'studia',
  ['pramene'], ['p18', 'p1800'], ['kysuce'], [25], titleEn='Archival Sources for Researching the Unknown History of Kysuce Villages at the End of Feudalism')
w('samosprava-nova-bystrica', 'Samospráva obce Nová Bystrica v I. polovici 19. storočia na základe obecných účtovných kníh', 2011, 'studia',
  ['slachta', 'pramene'], ['p1800'], ['nova-bystrica'], [26], titleEn='Self-Government of Nová Bystrica in the First Half of the 19th Century Based on Village Account Books')
w('verbovacky-terra-kisucensis', 'Verbovačky na Kysuciach v prvej polovici 19. storočia', 2013, 'studia', ['vojny'], ['p1800'], ['kysuce'], [27],
  titleEn='Military Recruitment in Kysuce in the First Half of the 19th Century')
w('zidovska-komunita-cadciansky-distrikt', 'Židovská komunita v Čadčianskom dištrikte panstva Strečno do polovice 19. storočia', 2013, 'studia',
  ['soc'], ['p18', 'p1800'], ['cadca', 'strecno'], [28], titleEn='The Jewish Community in the Čadca District of the Strečno Estate up to the Mid-19th Century')
w('prenajom-starohradske-panstvo', 'Prenájom hospodárskych úžitkov na konci feudalizmu v Starohradskom panstve', 2014, 'studia', ['hosp', 'slachta'], ['p18', 'p1800'],
  ['stary-hrad', 'varin'], [29], titleEn='Leasing of Seigneurial Revenues at the End of Feudalism on the Starý hrad Estate')
w('pltnictvo', 'Z dejín obchodu s drevom a pltníctva na Kysuciach v prvej polovici 19. storočia v svetle archívnych prameňov', 2014, 'studia',
  ['hosp', 'doprava'], ['p1800'], ['kysuce', 'bystricka-dolina'], [30, 104, 105, 132],
  titleEn='Timber Trade and Rafting in Kysuce in the First Half of the 19th Century in the Light of Archival Sources')
w('cadca-prva-polovica-19', 'Čadca v prvej polovici 19. storočia', 2014, 'studia', ['slachta', 'hosp', 'soc'], ['p1800'], ['cadca'], [31, 64, 72, 123],
  titleEn='Čadca in the First Half of the 19th Century')
w('hladomory', 'Hladomory a vysťahovalectvo v severnej časti Trenčianskej stolice na konci feudalizmu', 2015, 'studia', ['soc'], ['p18', 'p1800'],
  ['kysuce'], [32], titleEn='Famines and Emigration in the Northern Part of Trencsén County at the End of Feudalism',
  textFile='Hladomory v severnej časti Trenčianskej stolice')
w('zbojnictvo-kysuce', 'Zbojníctvo na Kysuciach v druhej polovici 18. storočia a prvej polovici 19. storočia', 2014, 'studia', ['pravo'], ['p18', 'p1800'],
  ['kysuce', 'bystricka-dolina'], [33, 108, 109, 133], titleEn='Brigandage in Kysuce in the Second Half of the 18th and First Half of the 19th Century', featured=True)
w('zdravotne-pomery', 'Zdravotné pomery, epidémie a alkoholizmus v severnej časti Trenčianskej stolice na prahu modernej doby', 2015, 'studia',
  ['soc'], ['p18', 'p1800'], ['kysuce'], [34], titleEn='Health Conditions, Epidemics and Alcoholism in the Northern Part of Trencsén County on the Threshold of the Modern Era',
  textFile='Liščák - Zdravotné pomery štúdia')
w('verbovacky-vojenska-historia', 'Verbovačky (vojenské odvody) v žilinskom slúžnovskom obvode Trenčianskej stolice v prvej polovici 19. storočia', 2016, 'studia',
  ['vojny'], ['p1800'], ['kysuce', 'zilina'], [35, 106, 107, 134], titleEn='Military Conscription in the Žilina District of Trencsén County in the First Half of the 19th Century')
w('brichta-sevcik-intibus', 'Ignác Brichta, Ignác Ševčík a Juraj Intibus – národne zmýšľajúci vrcholoví predstavitelia panstiev Strečno a Bytča', 2017, 'studia',
  ['slachta'], ['p1800', 'p1848'], ['strecno', 'cadca'], [36, 89, 90], authors=['Liščák, Marián', 'Adamčík, Tomáš'],
  titleEn='Ignác Brichta, Ignác Ševčík and Juraj Intibus: Nationally Minded Senior Officials of the Strečno and Bytča Estates')
w('oselnica', 'Spory panstiev Teplička a Gbeľany o osadu Oselnica v 18. storočí', 2018, 'studia', ['slachta', 'pravo'], ['p18'],
  ['harvelka', 'nova-bystrica', 'teplicka'], [37, 91, 92], titleEn='Disputes between the Teplička and Gbeľany Estates over the Settlement of Oselnica in the 18th Century',
  textFile='Spory panstiev Teplička a Gbeľany o osadu Oselnica v 18. storočí')
w('sinovci', 'Juraj a Šimon Sinovci – majitelia Tepličianskeho panstva v 19. storočí', 2018, 'studia', ['slachta'], ['p1800', 'p1848'], ['teplicka'], [38],
  titleEn='Juraj and Šimon Sina – Owners of the Teplička Estate in the 19th Century')
w('valasi', 'Príchod valachov do severnej časti Trenčianskej stolice', 2019, 'studia', ['soc', 'hosp'], ['p17', 'p18'], ['kysuce'],
  [39, 117, 118, 119, 120, 121, 124, 125], titleEn='The Arrival of the Vlachs in the Northern Part of Trencsén County',
  textFile='Marián Liščák - Valašská kolonizácia', featured=True)
w('uradnici-strecno', 'Úradníci panstva Strečno v zrkadle zamestnaneckých súpisov z konca 18. a prvej polovice 19. storočia', 2020, 'studia',
  ['slachta'], ['p18', 'p1800'], ['strecno', 'cadca'], [40], yearUncertain=True,
  titleEn='Officials of the Strečno Estate as Reflected in Staff Registers from the Late 18th and First Half of the 19th Century',
  textFile='Úradníci panstva Strečno v zrkadle zamestnaneckých súpisov z konca 18. a prvej polovice 19. storočia')
w('liehovarnictvo-zkm', 'Liehovarníctvo na území Kysúc do polovice 19. storočia', 2020, 'studia', ['hosp'], ['p18', 'p1800'], ['kysuce'], [41], yearUncertain=True,
  titleEn='Distilling in the Kysuce Region up to the Mid-19th Century', textFile='Liehovarníctvo na území Kysúc do polovice 19. storočia - final')
w('liehovarnictvo-hz', 'Liehovarníctvo na Slovensku so zreteľom na Kysuce do polovice 19. storočia', 2021, 'studia', ['hosp'], ['p18', 'p1800'], ['kysuce'], [42], yearUncertain=True,
  titleEn='Distilling in Slovakia with Regard to Kysuce up to the Mid-19th Century')
w('pivovarnictvo', 'Pivovarníctvo na území Kysúc do konca 19. storočia', 2019, 'studia', ['hosp'], ['p18', 'p1800', 'p1848'], ['kysuce'], [43, 103, 113],
  titleEn='Brewing in the Kysuce Region up to the End of the 19th Century', textFile='Pivovarníctvo na území Kysúc do konca 19. storočia', featured=True)
w('lowenburgovci', 'Ján Jakub a Fridrich Löwenburgovci ako verní stúpenci Habsburgovcov a majitelia Tepličianskeho panstva na konci 17. a začiatkom 18. storočia',
  2019, 'studia', ['slachta', 'vojny'], ['p17', 'p18'], ['teplicka'], [44],
  titleEn='Johann Jakob and Friedrich Löwenburg: Loyal Supporters of the Habsburgs and Owners of the Teplička Estate in the Late 17th and Early 18th Century',
  textFile='Ján Jakub a Fridrich Lowenburgovci')
w('siroty', 'Sirotské záležitosti panstiev Strečno a Teplička v prvej polovici 19. storočia', 2020, 'studia', ['soc', 'pravo'], ['p1800'],
  ['strecno', 'teplicka', 'kysuce'], [45, 111], titleEn='Orphan Affairs on the Strečno and Teplička Estates in the First Half of the 19th Century',
  textFile='Liščák 8.10')
w('cadca-nove-vyskumy', 'Z nových výskumov k dejinám Čadce v prvej polovici 19. storočia', 2014, 'studia', ['slachta', 'soc'], ['p1800'], ['cadca'], [46],
  titleEn='New Research on the History of Čadca in the First Half of the 19th Century')
w('cholera', 'Cholera na horných Kysuciach v 19. storočí', 2023, 'studia', ['soc'], ['p1800', 'p1848'], ['kysuce', 'nova-bystrica', 'stara-bystrica'],
  [51, 114], container='Zborník Kysuckého múzea', volume='XXIV', number='1-2', pages='45–62', issn='2644-6812',
  titleEn='Cholera in Upper Kysuce in the 19th Century', textFile='Cholera na horných Kysuciach v 19. storočí - final', featured=True)
w('volby-richtarov', 'Keď každý rok iný richtársku palicu nosil alebo voľby richtárov v Čadci a okolí v prvej polovici 19. storočia', 2024, 'studia',
  ['slachta', 'pravo'], ['p1800'], ['cadca', 'rakova', 'svrcinovec', 'skalite'], container='Zborník Kysuckého múzea', volume='XXV', number='1-2',
  pages='95–116', issn='2644-6812', titleEn='When a Different Man Carried the Mayor’s Staff Every Year: Elections of Village Mayors in Čadca and Its Surroundings in the First Half of the 19th Century',
  textFile='Richtárske voľby štúdia upravená', featured=True)
w('kaplnky-nova-bystrica', 'Kaplnky, sochy, kríže a Božie muky v Novej Bystrici', 2024, 'studia', ['cirk'], ['p18', 'p1800', 'p1848', 'p1918'],
  ['nova-bystrica', 'vychylovka'], [50, 52, 59, 86, 87, 142, 143, 146, 150], container='Zborník Kysuckého múzea', volume='XXV', number='1-2',
  pages='237–260', issn='2644-6812', titleEn='Chapels, Statues, Crosses and Wayside Shrines in Nová Bystrica')
w('kuruci-1680', 'Keď kuruci Kysuce plienili, alebo zabudnutá etapa vojenských dejín Kysúc', 2026, 'studia', ['vojny'], ['p17'], ['kysuce', 'cadca'],
  status='manuscript', titleEn='When the Kuruc Rebels Plundered Kysuce: A Forgotten Chapter of the Military History of the Region',
  textFile='Ked_kuruci_Kysuce_plienili_studia_nova_verzia')
w('fenomen-zbojnictva', 'Fenomén zbojníctva v oblasti Kysúc v 17. a 18. storočí', 2026, 'studia', ['pravo'], ['p17', 'p18'], ['kysuce'],
  status='manuscript', titleEn='The Phenomenon of Brigandage in Kysuce in the 17th and 18th Centuries',
  textFile='Fenomén zbojníctva v oblasti Kysúc - final (návrhy strán Komoniecki)')
w('spory-o-racu', 'Spory o vrch Rača', 2022, 'studia', ['slachta', 'pravo'], ['p18'], ['stara-bystrica', 'oscadnica'], status='manuscript',
  titleEn='Disputes over Rača Hill', textFile='Spory o Raču')
w('fragmenty-knm-18', 'Fragmenty z dejín Kysuckého Nového Mesta v prvej polovici 18. storočia', 2022, 'studia', ['hosp', 'soc'], ['p18'],
  ['kysucke-nove-mesto'], status='inpress', needsCheck='zborník z konferencie KNM – vyšiel?',
  titleEn='Fragments from the History of Kysucké Nové Mesto in the First Half of the 18th Century', textFile='Kysucké Nové Mesto v prvej polovici 18. storočia')
w('budmericka-inspiracia', 'Monografia Poctivá obec Budmerická ako inšpirácia k spracovaniu dejín Bystrických obcí na Kysuciach v 18. a 19. storočí', 2025,
  'studia', ['pramene'], ['p18', 'p1800'], ['bystricka-dolina'], status='manuscript',
  titleEn='The Monograph “Poctivá obec Budmerická” as Inspiration for Writing the History of the Bystrica Valley Villages',
  textFile='Monografia Poctivá obec Budmerická ako inšpirácia k spracovaniu dejín Bystrických obcí na Kysuciach v 18. a 19. storočí')
w('koncepcia-mkd', 'Koncepcia dobudovania Múzea kysuckej dediny vo Vychylovke', 2022, 'studia', ['pramene'], ['p1918'], ['vychylovka'],
  authors=['Liščák, Marián', 'Sobola, Marek'], status='manuscript', titleEn='A Concept for Completing the Museum of the Kysuce Village in Vychylovka')

# ---------------- EDÍCIE PRAMEŇOV ----------------
w('haydin-bystricka-dolina', 'Imre Haydin: O Bystrickej doline (preklad a edícia)', 2022, 'edicia', ['pramene', 'soc'], ['p1848'], ['bystricka-dolina', 'stara-bystrica'],
  status='manuscript', needsCheck='vyšlo v monografii Stará Bystrica?', titleEn='Imre Haydin: On the Bystrica Valley (translation and edition)', textFile='Stará-Bystrica-final')
w('skrizelne-pozar-1786', 'Keď horel majer v Skríželnom (výsluch svedkov z roku 1786)', 2024, 'edicia', ['pramene', 'pravo'], ['p18'], ['stara-bystrica'],
  status='manuscript', titleEn='When the Manor Farm at Skríželné Burned: Witness Interrogation of 1786', textFile='Keď horel majer v Skíželnom')
w('supis-danovnikov-1715', 'Súpis daňovníkov z roku 1715', 2011, 'edicia', ['pramene'], ['p18'], ['nova-bystrica'], [49],
  titleEn='The Taxpayer Register of 1715 (Nová Bystrica)')

# ---------------- POPULÁRNE ČLÁNKY ----------------
def c(id, title, year, themes, periods, places, ed=(), **kw):
    w(id, title, year, 'clanok', themes, periods, places, ed, **kw)

c('nb-v-sprave-teplicka', 'Nová Bystrica v správe panstva Teplička', 2011, ['slachta'], ['p18', 'p1800'], ['nova-bystrica', 'teplicka'], [47])
c('historia-panstva-strecno', 'História panstva Strečno', 2011, ['slachta'], ['p17', 'p18', 'p1800'], ['strecno'], [48])
c('vystahovalectvo-nb', 'Vysťahovalectvo z Novej Bystrice v prvej polovici 19. storočia', 2011, ['soc'], ['p1800'], ['nova-bystrica'], [53])
c('javorinska-veza', 'Javorinská veža v Novej Bystrici – jedna z najzáhadnejších stavieb v dejinách obce', 2011, ['cirk', 'doprava'], ['p1848'], ['nova-bystrica'], [54, 135])
c('vznik-riecnice-vychylovky', 'Vznik Riečnice a Vychylovky', 2012, ['soc', 'slachta'], ['p18', 'p1800'], ['riecnica', 'vychylovka'], [55])
c('krcmarske-remeslo', 'Krčmárske remeslo v Bystrickej doline', 2012, ['hosp'], ['p18', 'p1800'], ['bystricka-dolina'], [56, 116, 126, 147])
c('dreveny-chlieb', 'Drevený chlieb', 2012, ['soc'], ['p1800'], ['bystricka-dolina'], [57, 61])
c('zidovska-komunita-bd', 'Židovská komunita v Bystrickej doline', 2012, ['soc'], ['p18', 'p1800', 'p1848', 'p1918'], ['bystricka-dolina', 'stara-bystrica'],
  [58, 62, 63, 66, 148, 127])
c('krasnanske-mosty', 'Krasňanské staré kamenné mosty', 2012, ['doprava'], ['p1848'], ['krasno'], [60])
c('kuricovci', 'Ján a Jozef Kuricovci – zabudnutí sochári', 2012, ['cirk'], ['p1800', 'p1848'], ['nova-bystrica', 'kysuce'], [65],
  textFile='Kuricovci - kysuckí sochári', fullText=True)
c('mlynarske-remeslo', 'Mlynárske remeslo v Bystrickej doline', 2013, ['hosp'], ['p18', 'p1800', 'p1848'], ['bystricka-dolina'], [67, 136])
c('krasno-koniec-feudalizmu', 'Krásno nad Kysucou na konci feudalizmu', 2013, ['slachta', 'soc'], ['p18', 'p1800'], ['krasno'], [68, 131, 77])
c('zabudnuti-zbojnici', 'Zabudnutí zbojníci', 2014, ['pravo'], ['p18'], ['bystricka-dolina'], [69, 70])
c('hladomor-1847', 'Hladomor 1847 v Bystrickej doline', 2014, ['soc'], ['p1800'], ['bystricka-dolina'], [71])
c('co-pestovali-predkovia', 'Čo pestovali naši predkovia? Pestovanie v Novej Bystrici', 2015, ['hosp'], ['p18', 'p1800'], ['nova-bystrica'], [73, 144])
c('zo-zivota-nb-pred-1770', 'Zo života obyvateľov Novej Bystrice pred rokom 1770', 2015, ['soc'], ['p18'], ['nova-bystrica'], [74, 84])
c('rakova-prah-modernej-doby', 'Kysucké obce na prahu modernej doby: Raková', 2016, ['slachta', 'soc'], ['p18', 'p1800'], ['rakova'], [75, 128])
c('zakopcie-prah-modernej-doby', 'Kysucké obce na prahu modernej doby: Zákopčie', 2016, ['slachta', 'soc'], ['p18', 'p1800'], ['zakopcie'], [76, 129])
c('svrcinovec-prah-modernej-doby', 'Kysucké obce na prahu modernej doby: Svrčinovec', 2016, ['slachta', 'soc'], ['p18', 'p1800'], ['svrcinovec'], [78])
c('zborov-prah-modernej-doby', 'Kysucké obce na prahu modernej doby: Zborov nad Bystricou', 2016, ['slachta', 'soc'], ['p18', 'p1800'], ['zborov'], [79, 130])
c('skalite-prah-modernej-doby', 'Kysucké obce na prahu modernej doby: Skalité', 2016, ['slachta', 'soc'], ['p18', 'p1800'], ['skalite'], [83])
c('kriz-stary-cintorin-nb', 'Posvätenie novopostaveného kríža na starom cintoríne v Novej Bystrici', 2016, ['cirk'], ['p1918'], ['nova-bystrica'], [80, 81, 82])
c('peter-rath', 'Peter Ráth – poslanec Uhorského snemu za Čadcu, staviteľ a generálny riaditeľ Košicko-bohumínskej železnice', 2017,
  ['doprava', 'slachta'], ['p1848'], ['cadca'], [85, 141])
c('vojaci-nb-1sv', 'Vojaci z Novej Bystrice v prvej svetovej vojne', 2018, ['vojny'], ['p1848'], ['nova-bystrica', 'riecnica', 'vychylovka'], [93, 94])
c('krasno-najstarsie', 'Krásno nad Kysucou je na horných Kysuciach najstaršie', 2017, ['slachta'], ['p17'], ['krasno'], [95], yearUncertain=True)
c('knm-vysady-1325', 'Mestské výsady už od roku 1325: Kysucké Nové Mesto sa hrdí viacerými prvenstvami na Kysuciach', 2017, ['slachta'], ['p17'],
  ['kysucke-nove-mesto'], [96], yearUncertain=True)
c('cadca-horuce-uzemie', 'Čadcu založili na „horúcom území“', 2017, ['slachta', 'vojny'], ['p17'], ['cadca'], [97], yearUncertain=True)
c('alexander-schild', 'Alexander Schild – zhotoviteľ najstarších fotografií Kysúc', 2019, ['pramene', 'doprava'], ['p1848'], ['kysuce'], [98])
c('nb-noviny-20-stor', 'Nová Bystrica vo svetle novinových článkov z prvej polovice 20. storočia', 2019, ['soc', 'pramene'], ['p1848', 'p1918'],
  ['nova-bystrica'], [99, 100])
c('najstarsia-fotografia-ziliny', 'Najstaršia fotografia Žiliny pochádza z roku 1871', 2019, ['pramene'], ['p1848'], ['zilina'], [101])
c('busta-frantiska-jozefa', 'Busta cisára Františka Jozefa I. v Čadci', 2020, ['vojny', 'pramene'], ['p1848'], ['cadca'], [102, 112])
c('vlakova-lupez-1914', 'Veľká vlaková lúpež na Kysuciach (1914)', 2020, ['doprava', 'pravo'], ['p1848'], ['kysuce'], [110, 115])
c('epidemie-na-kysuciach', 'Kysuce postihlo už niekoľko veľkých epidémií', 2020, ['soc'], ['p18', 'p1800', 'p1848'], ['kysuce'], [], yearUncertain=False,
  note='zlúčené do štúdie Cholera – ponechané ako samostatný popularizačný text')  # placeholder removed below
c('windischgratz', 'V obci Klubina bola skláreň, v Starej Bystrici sa spracovávala železná ruda. Jozef Windischgrätz a jeho podnikanie', 2020,
  ['hosp', 'slachta'], ['p1800', 'p1848'], ['klubina', 'stara-bystrica'], [122])
c('lesne-hospodarstvo-bd', 'Vývoj lesného hospodárstva v Bystrickej doline do konca 19. storočia', 2022, ['hosp'], ['p18', 'p1800', 'p1848'],
  ['bystricka-dolina'], [145])
c('pavol-stocek', 'Pavol Stoček a jeho rodina', 2022, ['soc', 'hosp'], ['p18'], ['kysucke-nove-mesto'], [139])
c('vystava-ornamentu', 'Jedinečná výstava ornamentálnej výzdoby v Kysuckom múzeu', 2022, ['pramene'], ['p1918'], ['cadca'], [140],
  authors=['Liščák, Marián', 'Krkošková, Martina'])
c('kostol-sv-michala-130', '130. výročie výstavby kostola sv. Michala Archanjela v Starej Bystrici', 2022, ['cirk'], ['p1848'], ['stara-bystrica'],
  container='Bystrické zvesti', status='published')
c('kanadsky-research-report', 'Research report (University of Ottawa)', 2014, ['pramene'], ['p1848', 'p1918'], ['kysuce'], [149], type_override='ina')
# --- 2023 – 2026 populárne články z rukopisov ---
c('zborov-klubina-kamenna', 'Keď sa Zborovania s Klubinčanmi o Kamenné preli', 2023, ['slachta', 'pravo'], ['p18'], ['zborov', 'klubina'],
  status='manuscript', textFile='Keď sa Zborovania s Klubičnanmi o Kamennú preli', fullText=True)
c('vychylovski-zbojnici', 'Krátky ale pravdivý príbeh o Vychylovských zbojníkoch', 2023, ['pravo'], ['p18'], ['vychylovka', 'bystricka-dolina'],
  status='manuscript', textFile='Krátky ale pravdivý príbeh o Vychylovských zbojníkoch', fullText=True)
c('krasno-pred-urbarom', 'Ako žili Krasňania pred zavedením urbárskej regulácie Márie Terézie', 2024, ['slachta', 'soc'], ['p18'], ['krasno'],
  status='manuscript', textFile='Krásno nad Kysucou články', fullText=True)
c('nb-kysucke-hlasy', 'Nová Bystrica na riadkoch Kysuckých hlasov', 2024, ['soc', 'pramene'], ['p1918'], ['nova-bystrica'],
  status='manuscript', textFile='Nová Bystrica na riadkoch Kysuckých hlasov', fullText=True)
c('pomenovanie-kysuc', 'Pomenovanie Kysúc vo svetle archívnych dokumentov na prahu modernej doby', 2024, ['pramene'], ['p18', 'p1800'], ['kysuce'],
  status='manuscript', textFile='Pomenovanie Kysuc vo svetle archívnych dokumentov na prahu modernej doby', fullText=True)
c('zabudnuta-cesta', 'Zabudnutá cesta', 2025, ['doprava'], ['p18', 'p1800'], ['bystricka-dolina'], status='manuscript', textFile='Zabudnutá cesta', fullText=True)
c('spor-o-velku-racu', 'Spor o vrch Veľká Rača', 2023, ['slachta', 'pravo'], ['p18'], ['stara-bystrica', 'oscadnica'], status='manuscript',
  textFile='Spor o Raču', fullText=True)
c('janosik-zilinski-mestania', 'Juraj Jánošík verzus žilinskí mešťania', 2026, ['pravo'], ['p18'], ['zilina', 'kysuce'], status='manuscript',
  textFile='Juraj Jánošík verzus žilinskí mešťania', fullText=True)
c('krach-sporitelne', 'Krach Čadčianskej sporiteľne v roku 1885', 2026, ['hosp'], ['p1848'], ['cadca'], status='manuscript',
  textFile='Krach Čadčianskej sporiteľne 1885', fullText=True)
c('povazsky-list-2', 'Považský list ako zdroj zásadných informácií k dejinám Kysúc (2. časť)', 2026, ['pramene'], ['p1848'], ['kysuce', 'cadca'],
  status='manuscript', textFile='Považský list ako zdroj zásadných informácií 2', fullText=True)
c('mor-turzovka-1713', '„Odkiaľ sa k nám pretočil, sám milý Pán Boh vie“ alebo morová epidémia v Turzovke koncom roka 1713', 2026, ['soc'], ['p18'],
  ['turzovka'], status='manuscript')

# ---------------- INÉ ----------------
w('dizertacia', 'Vybrané aspekty zo sociálneho a hospodárskeho života na panstvách severnej časti Trenčianskej stolice od konca 18. do polovice 19. storočia',
  2015, 'ina', ['hosp', 'soc', 'slachta'], ['p18', 'p1800'], ['kysuce', 'strecno', 'teplicka', 'budatin', 'stary-hrad'], [152],
  subtype='dizertačná práca', publisher='Univerzita Mateja Bela, Filozofická fakulta', address='Banská Bystrica',
  titleEn='Selected Aspects of Social and Economic Life on the Estates of the Northern Part of Trencsén County from the Late 18th to the Mid-19th Century (PhD thesis)')
w('recenzia-popelka', 'Recenzia: POPELKA, Petr: Zrod moderního podnikatelstva (2011)', 2012, 'ina', ['hosp'], ['p1800', 'p1848'], [], [151], subtype='recenzia')
w('rozhovor-mojekysuce-1', 'Kysucký historik Marián Liščák: Zabudnuté lokálne dejiny treba dať do povedomia (rozhovor)', 2021, 'ina', ['pramene'], [], [], [137],
  subtype='rozhovor', yearUncertain=True, authors=['mojekysuce.sk'])
w('rozhovor-mojekysuce-2', 'Rozprávanie o histórii s Mariánom Liščákom (2. časť rozhovoru)', 2021, 'ina', ['pramene'], [], [], [138],
  subtype='rozhovor', yearUncertain=True, authors=['mojekysuce.sk'])

# odstráň pomocný placeholder bez zdroja
W[:] = [x for x in W if x['id'] != 'epidemie-na-kysuciach']
# článok "Kysuce postihlo už niekoľko veľkých epidémií" je online pretlač – patrí k štúdii Cholera (už v ed)

# ---------------- MIESTA ----------------
PLACES = {
 # slug: (názov, lat, lon, skupina)
 'kysuce': ('Kysuce (celý región)', 49.37, 18.80, 'region'),
 'bystricka-dolina': ('Bystrická dolina', 49.36, 18.98, 'region'),
 'cadca': ('Čadca', 49.4377, 18.7898, 'obec'),
 'kysucke-nove-mesto': ('Kysucké Nové Mesto', 49.3008, 18.7856, 'obec'),
 'krasno': ('Krásno nad Kysucou', 49.3956, 18.8357, 'obec'),
 'stara-bystrica': ('Stará Bystrica', 49.3436, 18.9070, 'obec'),
 'nova-bystrica': ('Nová Bystrica', 49.3655, 19.1380, 'obec'),
 'vychylovka': ('Vychylovka', 49.3667, 19.0839, 'obec'),
 'riecnica': ('Riečnica (zatopená)', 49.3830, 19.0450, 'obec'),
 'harvelka': ('Harvelka / Oselnica', 49.3790, 19.0200, 'obec'),
 'zborov': ('Zborov nad Bystricou', 49.3720, 18.9070, 'obec'),
 'klubina': ('Klubina', 49.3620, 18.9620, 'obec'),
 'rakova': ('Raková', 49.4447, 18.7344, 'obec'),
 'stazkov': ('Staškov', 49.4300, 18.7148, 'obec'),
 'vysoka': ('Vysoká nad Kysucou', 49.3833, 18.5747, 'obec'),
 'svrcinovec': ('Svrčinovec', 49.4806, 18.7914, 'obec'),
 'skalite': ('Skalité', 49.4983, 18.8981, 'obec'),
 'zakopcie': ('Zákopčie', 49.4083, 18.7208, 'obec'),
 'oscadnica': ('Oščadnica', 49.4400, 18.8800, 'obec'),
 'turzovka': ('Turzovka', 49.4044, 18.6253, 'obec'),
 'oskerda': ('Oškerda (Kysucké Nové Mesto)', 49.3110, 18.7620, 'obec'),
 'teplicka': ('Teplička nad Váhom (panstvo)', 49.2142, 18.7953, 'okolie'),
 'strecno': ('Strečno (panstvo)', 49.1758, 18.8647, 'okolie'),
 'budatin': ('Budatín (panstvo)', 49.2392, 18.7428, 'okolie'),
 'stary-hrad': ('Starý hrad (panstvo)', 49.1950, 18.8930, 'okolie'),
 'varin': ('Varín', 49.2075, 18.8714, 'okolie'),
 'zilina': ('Žilina', 49.2231, 18.7394, 'okolie'),
}

THEMES = {
 'hosp': ('Hospodárske dejiny', 'Economic history', 'remeslá, liehovarníctvo, pivovarníctvo, pltníctvo, krčmy, lesy'),
 'cirk': ('Cirkevné dejiny a sakrálne pamiatky', 'Church history & sacred monuments', 'kostoly, kaplnky, sochy, kríže'),
 'soc': ('Sociálne dejiny a každodennosť', 'Social history & everyday life', 'epidémie, hladomory, siroty, vysťahovalectvo, židovské komunity'),
 'slachta': ('Šľachta, panstvá a správa', 'Nobility, estates & administration', 'panstvá, úradníci, richtári, urbáre, samospráva'),
 'doprava': ('Doprava a technika', 'Transport & technology', 'železnica, cesty, mosty, fotografia'),
 'vojny': ('Vojny, vojsko a pamäť', 'Wars, military & memory', 'kuruci, verbovačky, 1848/49, prvá svetová vojna'),
 'pravo': ('Právo, súdnictvo a zbojníctvo', 'Law, justice & brigandage', 'súdne spory, zbojníci, Forum Vicecomitis'),
 'pramene': ('Pramene, edície a múzejníctvo', 'Sources, editions & museum work', 'archívne pramene, edície, Múzeum kysuckej dediny'),
}
PERIODS = {
 'p17': ('17. storočie', '17th century', 1600, 1699),
 'p18': ('18. storočie', '18th century', 1700, 1799),
 'p1800': ('1800 – 1848', '1800–1848', 1800, 1848),
 'p1848': ('1848 – 1918', '1848–1918', 1848, 1918),
 'p1918': ('po roku 1918', 'after 1918', 1918, 2100),
}
TYPES = {
 'studia': ('Štúdia', 'Study'), 'clanok': ('Článok', 'Article'), 'kapitola': ('Kapitola v monografii', 'Book chapter'),
 'kniha': ('Kniha', 'Book'), 'edicia': ('Edícia prameňa', 'Source edition'), 'video': ('Video', 'Video'), 'ina': ('Iné', 'Other'),
}

# =====================================================================
# DOPLNOK podľa „životopis a publikačná činnosť – webstránka 2026“
# edn = indexy do raw2.json (nový zoznam 2026)
# =====================================================================
import json as _json, os as _os
_old2new = {int(k): v for k, v in _json.load(open(_os.path.join(_os.path.dirname(__file__), 'oldmap.json'))).items()}
for _x in W:
    _x['edn'] = [_old2new[i] for i in _x.pop('ed')]
_ID = {x['id']: x for x in W}

def upd(id, add=(), **kw):
    x = _ID[id]; x['edn'] = x.get('edn', []) + list(add); x.update(kw)

def nw(id, title, year, type, themes, periods, places, edn=(), **kw):
    w(id, title, year, type, themes, periods, places, ())
    x = W[-1]; x.pop('ed'); x['edn'] = list(edn); x.update(kw); _ID[id] = x

# --- knihy ---
upd('strateni-v-case', [5], status='published', needsCheck=None, publisher='Vydavateľstvo MAGMA', address='Čadca',
    isbn='978-80-570-5154-1', pagesTotal=128)
upd('bystricka-dolina-v-dobe-karola-brancika', [6], year=2024, status='published', needsCheck='ISBN, počet strán',
    authors=['Liščák, Marián', 'Judák, Viliam'], publisher='Vydavateľstvo MAGMA', address='Čadca')
nw('trunek', '„Trunek“. Výroba a distribúcia alkoholu na Kysuciach do polovice 19. storočia', 2026, 'kniha', ['hosp', 'soc'],
   ['p17', 'p18', 'p1800'], ['kysuce'], [7], publisher='Kysucké múzeum v Čadci', address='Čadca', isbn='978-80-89751-37-2',
   pagesTotal=144, featured=True, titleEn='“Trunek”: The Production and Distribution of Alcohol in Kysuce up to the Mid-19th Century',
   note='Recenzenti: Mgr. Alica Kurhajcová, PhD., prof. PhDr. Dušan Škvarna, PhD.')
nw('zborov-monografia', 'Zborov nad Bystricou v premenách času: monografia obce', 2025, 'kniha', ['slachta', 'soc', 'cirk', 'hosp'],
   ['p17', 'p18', 'p1800', 'p1848', 'p1918'], ['zborov'], [26], authors=['Liščák, Marián (a kol.)'], role='hlavný autor a zostavovateľ',
   publisher='Obec Zborov nad Bystricou', address='Zborov nad Bystricou', isbn='978-80-570-6229-5', pagesTotal=519, featured=True,
   titleEn='Zborov nad Bystricou through the Changes of Time: A Village Monograph')
nw('alojz-funak', 'Alojz Fuňák', 2024, 'kniha', ['soc'], ['p1918'], ['zborov'], [228], authors=['Liščák, Marián', 'Fuňáková, Malvína'],
   publisher='Obec Zborov nad Bystricou', address='Zborov nad Bystricou', pagesTotal=12, titleEn='Alojz Fuňák')

# --- kapitoly ---
upd('klubina-1648-1914', [27], status='published', container=None, pages='83–140', isbn='978-80-570-8776-2')
upd('klubina-konuchova', [28], status='published', container=None, pages='325–333', isbn='978-80-570-8776-2')
upd('varin-1770-1848', [229], status='inpress', title='Varín v rokoch 1770 – 1848; Remeslá a cechy vo Varíne', container=None,
    note='Rukopis odovzdaný 17. 7. 2026 (zost. Tomáš Adamčík, Martin Turóci).')

# --- štúdie ---
upd('koncepcia-mkd', [32], status='published', year=2023)
upd('cholera', [53])
upd('volby-richtarov', [54, 187, 188])
upd('kaplnky-nova-bystrica', [55, 182])
upd('oskerda', [56], type='studia', status='published', year=2024, needsCheck='strany v zborníku', container=None)
upd('budmericka-inspiracia', [57], status='published', year=2025, needsCheck='rok vydania (Historický zborník roč. 35)')
upd('fenomen-zbojnictva', [230], status='inpress', note='Odovzdané 2. 11. 2026 do zborníka k jubileu bývalej riaditeľky ŠA v Bytči.')
upd('kuruci-1680', [231], status='inpress', note='Odovzdané do Zborníka Kysuckého múzea 25. 11. 2026.')
upd('fragmenty-knm-18', status='manuscript', needsCheck=None,
    note='Prednesené na konferencii k 770. výročiu KNM, 24. 10. 2024 (prečítala A. Paráčová).')
nw('uhorcik-studia', 'Všetkým známy a predsa nepoznaný príbeh Tomáša Uhorčíka', 2026, 'studia', ['pravo'], ['p18'], ['kysuce'], [232],
   status='inpress', note='Odovzdané do Zborníka Kysuckého múzea 11/2026.', titleEn='The Well-Known yet Unknown Story of Tomáš Uhorčík')
nw('wallachian-pastoralism', 'From Mobile Pastoralism to Sedentary Pastoralism? Wallachian Settlement and the Transformation of the Pastoral Economy in the Kysuce Region from the 16th to the 18th Century',
   2026, 'studia', ['hosp', 'soc'], ['p17', 'p18'], ['kysuce'], [235], status='manuscript', lang='en',
   note='Anotácia štúdie do kolektívneho zväzku o pastierstve v Karpatoch a na Balkáne (ed. Mihai Dragnea).')

# --- populárne články: doplnené vydania ---
upd('peter-rath', [100]); upd('alexander-schild', [195]); upd('krasnanske-mosty', [196])
upd('spor-o-velku-racu', [123, 132, 185, 215], status='published', title='Spor o vrch Veľká Rača (1748)')
upd('vychylovski-zbojnici', [128, 183, 210], status='published')
upd('zborov-klubina-kamenna', [129], status='published')
upd('nb-kysucke-hlasy', [133], status='published')
upd('krasno-pred-urbarom', [135], status='published', textPart=0)
upd('pomenovanie-kysuc', [137], status='published')
upd('zabudnuta-cesta', [141, 193], status='published')
upd('kostol-sv-michala-130', [144], container=None)
upd('janosik-zilinski-mestania', [214], status='published')
upd('krach-sporitelne', [218], status='published')
upd('mor-turzovka-1713', [219], status='published')
upd('povazsky-list-2', [233], status='inpress', fullText=False, note='Odovzdané do Kysuckého múzejníka 13. 10. 2026.')

def nc(id, title, year, themes, periods, places, edn, **kw):
    nw(id, title, year, 'clanok', themes, periods, places, edn, **kw)

nc('krasno-archivne-dokumenty', 'Krásno nad Kysucou vo svetle vybraných archívnych dokumentov', 2024, ['slachta', 'pramene'], ['p18', 'p1800'],
   ['krasno'], [134], textFile='Krásno nad Kysucou články', textPart=1, fullText=True, yearUncertain=True)
nc('zuzana-bakosova', 'Zuzana Bakošová – nevesta Žofie Bosniakovej', 2023, ['slachta'], ['p17'], ['strecno', 'kysuce'], [124, 184])
nc('bystricke-zvesti-historia', 'História obce: História v súčasnosti', 2022, ['pramene'], ['p1918'], ['stara-bystrica'], [125])
nc('stara-bystrica-kuricovci', 'Stará Bystrica v dobe Kuricovcov', 2022, ['cirk', 'soc'], ['p1800'], ['stara-bystrica'], [126])
nc('nb-380-vyrocie', 'Tristoosemdesiate výročie založenia Novej Bystrice', 2022, ['slachta'], ['p17'], ['nova-bystrica'], [127], yearUncertain=True)
nc('zvony-proti-burke', 'Prečo naši dedovia zvonili proti búrke', 2024, ['cirk', 'soc'], ['p18', 'p1800'], ['kysuce'], [130, 136], yearUncertain=True)
nc('lovcani', 'Kysuce na konci 19. storočia očami geografa Alojza Júliusa Lovčániho', 2024, ['pramene', 'soc'], ['p1848'], ['kysuce'], [131, 186])
nc('povoden-1813', 'Povodeň v roku 1813 ovplyvnila celé Kysuce', 2024, ['soc'], ['p1800'], ['kysuce'], [138])
nc('oscadnicky-majer', 'Oščadnický majer na konci feudalizmu', 2025, ['hosp', 'slachta'], ['p18', 'p1800'], ['oscadnica'], [142, 139])
nc('salajka-filip', 'Keď Filip na Bystriciach salajku pálil', 2025, ['hosp', 'pravo'], ['p18', 'p1800'], ['bystricka-dolina'], [140], yearUncertain=True)
nc('janovski-kupci', 'Janovskí kupci a Tepličianske panstvo', 2025, ['hosp', 'slachta'], ['p17', 'p18'], ['teplicka'], [143])
nc('povazsky-list-1', 'Považský list ako zdroj zásadných informácií o histórii Kysúc (1. časť)', 2026, ['pramene'], ['p1848'], ['kysuce', 'cadca'],
   [145, 211], issn='2729-7446')
nc('cadcianske-myto', 'Čadčianske mýto v časoch feudalizmu', 2025, ['doprava', 'hosp'], ['p18', 'p1800'], ['cadca'], [189], yearUncertain=True)
nc('kaplnka-mestan-svrcinovec', 'Kaplnka Sedembolestnej Panny Márie v osade u Mešťana vo Svrčinovci', 2026, ['cirk'], ['p1848'], ['svrcinovec'], [190])
nc('martin-portas', 'Kysucký zbojník Martin Portáš a jeho družina alebo kde pramenia zabudnuté zbojnícke príbehy', 2026, ['pravo'], ['p17', 'p18'],
   ['kysuce'], [191])
nc('sebastian-bury', 'Zbojník Sebastián Bury – postrach Živca i Kysúc', 2026, ['pravo'], ['p17', 'p18'], ['kysuce'], [192, 209])
nc('janosik-nove-fakty', 'Nové fakty o Jurajovi Jánošíkovi. Súdne procesy a hon na zbojníkov', 2026, ['pravo'], ['p18'], ['kysuce', 'zilina'], [194])
nc('tomas-uhorcik', 'Všetkým známy a predsa nepoznaný príbeh Tomáša Uhorčíka', 2026, ['pravo'], ['p18'], ['kysuce'], [197])
nc('babisova-1844', 'Krásno 1844: Prípad nenapraviteľnej kleptomanky Jany Babišovej', 2026, ['pravo', 'soc'], ['p1800'], ['krasno'], [198])
nc('kuruci-clanok', 'Keď kuruci Kysuce plienili, alebo zabudnutá etapa vojenských dejín Kysúc', 2026, ['vojny'], ['p17'], ['kysuce', 'cadca'], [199])
nc('bitka-pri-cadci-1680', 'Zabudnutá bitka pri Čadci (1680): Keď cisárske vojsko zahnalo kurucov', 2026, ['vojny'], ['p17'], ['cadca'], [200])
nc('carodejnica-lysicanova', 'Príbeh „čarodejnice“ Barbory Bystričanky Lysičanovej zo začiatku 18. storočia', 2026, ['pravo', 'soc'], ['p18'],
   ['bystricka-dolina'], [203])
nc('rok-bez-leta-1816', '1816 – Rok bez leta: Ako sopka v Indonézii priniesla hladomor na Kysuce', 2026, ['soc'], ['p1800'], ['kysuce'], [205])
nc('horelica', 'Minulosť z výšky – Horelica v prvej polovici 19. storočia', 2026, ['soc', 'slachta'], ['p1800'], ['cadca'], [206])
nc('klapka-turzovka-1866', 'Povstalci v Turzovke v roku 1866 alebo promenáda légie generála Klapku', 2026, ['vojny'], ['p1848'], ['turzovka'], [207])
nc('liptak-matejovic-1789', 'Lipták vs. Matejovič: Vojna o alkohol na Kysuciach (1789)', 2026, ['hosp', 'pravo'], ['p18'], ['kysuce'], [208])
nc('valasski-vojvodovia', 'Králi hôr: Kto boli valašskí vojvodovia', 2026, ['soc', 'slachta'], ['p17', 'p18'], ['kysuce'], [212])
nc('skalite-vojvoda', 'Ako jeden podpis vojvodu zničil vzťahy v rodine na 100 rokov (Skalité)', 2026, ['soc', 'pravo'], ['p18'], ['skalite'], [213])
nc('sport-19-storocie', 'Krátka exkurzia k dejinám žilinského a kysuckého športu v 19. storočí', 2026, ['soc'], ['p1848'], ['zilina', 'kysuce'], [216])
nc('zo-zivota-bd-1900', 'Zo života Bystrickej doliny koncom 19. a začiatkom 20. storočia', 2026, ['soc'], ['p1848'], ['bystricka-dolina'], [234],
   status='inpress', note='Odovzdané do Novobystrického hlásnika 22. 10. 2026.')

# --- videá (články s videom na mojekysuce.sk) ---
nw('video-pltnici', 'Zabudnutý svet kysuckých pltníkov', 2026, 'video', ['hosp', 'doprava'], ['p1800'], ['kysuce'], [201])
nw('video-valasi', 'Boli valasi skutočne mierumilovní pastieri? Príbeh od Vrátnej doliny po Veľkú Raču', 2026, 'video', ['soc'], ['p17', 'p18'], ['kysuce'], [202])
nw('video-battlaj-1846', 'Stratená pieseň, ktorú si zapísal notár Jozef Battlaj zo Starej Bystrice v roku 1846', 2026, 'video', ['pramene'], ['p1800'],
   ['stara-bystrica'], [204])
nw('video-vakula', 'Zabudnutý zbojník Matej Vakula – druh Martina Portáša', 2026, 'video', ['pravo'], ['p17', 'p18'], ['kysuce'], [217])

# --- médiá ---
nw('podcast-stroj-casu', 'Marián Liščák – So svojím strojom času sa vraciam do histórie Kysúc (podcast Kultúrne Kysuce)', 2023, 'ina', ['pramene'], [], [],
   subtype='rozhovor', url='https://www.kulturnekysuce.sk/podcasty/2882-marian-liscak-so-svojim-strojom-casu-sa-vraciam-do-historie-kysuc')
nw('podcast-lodno', 'Rozprávačské Lodno (podcast Kultúrne Kysuce)', 2023, 'ina', ['pramene'], [], [], subtype='rozhovor',
   url='https://www.kulturnekysuce.sk/podcasty/3036-rozpravacske-lodno')
nw('rogers-tv-2024', 'Rozhovor: Slovak Spectrum, Rogers TV Ottawa', 2024, 'video', ['soc'], ['p1848', 'p1918'], ['kysuce'], subtype='rozhovor',
   url='https://www.youtube.com/watch?v=F3lt9biqaKs', youtube='F3lt9biqaKs')

# opravy z pôvodného zoznamu: Kanadský research report je „iné“
upd('kanadsky-research-report', type='ina')
upd('kuricovci', fullText=True)
for _id in ['zborov-klubina-kamenna', 'vychylovski-zbojnici', 'krasno-pred-urbarom', 'nb-kysucke-hlasy', 'pomenovanie-kysuc',
            'zabudnuta-cesta', 'spor-o-velku-racu', 'janosik-zilinski-mestania', 'krach-sporitelne']:
    upd(_id, fullText=True)

# stav: default published
for _x in W:
    _x.setdefault('status', 'published')
    if _x.get('type_override'): _x['type'] = _x.pop('type_override')
    if _x.get('container') is None: _x.pop('container', None)
    if _x.get('needsCheck') is None: _x.pop('needsCheck', None)

RAW = _json.load(open(_os.path.join(_os.path.dirname(__file__), 'raw2.json')))
