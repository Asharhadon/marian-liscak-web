import { SITE } from '../site.config';

export type Lang = 'sk' | 'en' | 'hu' | 'pl' | 'de';
export const ALL_LANGS: Lang[] = ['sk', 'en', 'hu', 'pl', 'de'];
export const LANGS: Lang[] = ALL_LANGS;
export const LANG_NAMES: Record<Lang, string> = { sk: 'Slovensky', en: 'English', hu: 'Magyar', pl: 'Polski', de: 'Deutsch' };
export const LANG_SHORT: Record<Lang, string> = { sk: 'SK', en: 'EN', hu: 'HU', pl: 'PL', de: 'DE' };

// Segmenty URL podľa jazyka
export const SEG: Record<Lang, Record<string, string>> = {
  sk: { works: 'prace', places: 'obce', periods: 'obdobia', themes: 'temy', types: 'typy', videos: 'videa', books: 'knihy', about: 'o-mne', search: 'hladat', bibliography: 'bibliografia' },
  en: { works: 'works', places: 'places', periods: 'periods', themes: 'topics', types: 'types', videos: 'videos', books: 'books', about: 'about', search: 'search', bibliography: 'bibliography' },
  hu: { works: 'munkak', places: 'telepulesek', periods: 'korszakok', themes: 'temak', types: 'tipusok', videos: 'videok', books: 'konyvek', about: 'rolam', search: 'kereses', bibliography: 'bibliografia' },
  pl: { works: 'prace', places: 'miejscowosci', periods: 'okresy', themes: 'tematy', types: 'typy', videos: 'wideo', books: 'ksiazki', about: 'o-mnie', search: 'szukaj', bibliography: 'bibliografia' },
  de: { works: 'werke', places: 'orte', periods: 'epochen', themes: 'themen', types: 'typen', videos: 'videos', books: 'buecher', about: 'ueber-mich', search: 'suche', bibliography: 'bibliografie' },
};

// Route = kľúč stránky + parametre; z neho sa skladá URL v ľubovoľnom jazyku (hreflang, prepínač)
export type Route = { key: 'home' | 'works' | 'work' | 'places' | 'place' | 'periods' | 'period' | 'themes' | 'theme' | 'type' | 'videos' | 'books' | 'about' | 'search' | 'bibliography'; id?: string };
export function url(lang: Lang, r: Route): string {
  const s = SEG[lang];
  switch (r.key) {
    case 'home': return `/${lang}/`;
    case 'works': return `/${lang}/${s.works}/`;
    case 'work': return `/${lang}/${s.works}/${r.id}/`;
    case 'places': return `/${lang}/${s.places}/`;
    case 'place': return `/${lang}/${s.places}/${r.id}/`;
    case 'periods': return `/${lang}/${s.periods}/`;
    case 'period': return `/${lang}/${s.periods}/${r.id}/`;
    case 'themes': return `/${lang}/${s.themes}/`;
    case 'theme': return `/${lang}/${s.themes}/${r.id}/`;
    case 'type': return `/${lang}/${s.types}/${r.id}/`;
    default: return `/${lang}/${s[r.key]}/`;
  }
}

const sk = {
  hero_title: 'Zabudnuté dejiny Kysúc',
  hero_lead: 'Štúdie, knihy a články o obciach, panstvách a ľuďoch severozápadného Slovenska v 17. – 19. storočí. Z urbárov, obecných účtov a súdnych spisov.',
  search_ph: 'Obec, priezvisko, téma… napr. Riečnica', search_btn: 'Hľadať', quick: ['Zbojníci', 'Cholera', 'Krčmy', 'Valasi', 'Richtári'],
  browse_periods: 'Prechádzať podľa obdobia', latest_works: 'Najnovšie práce', show_all: 'Zobraziť všetky', books_n: (n: number) => `${n} kníh a monografií`,
  videos_title: 'Zabudnuté dejiny Kysúc na YouTube', videos_n: '134 videí na kanáli', cite_how: 'Ako citovať', all_n: (n: number) => `Všetky práce (${n})`,
  siteTitle: 'Marián Liščák – historik Kysúc',
  tagline: 'Regionálne dejiny Kysúc, Varína a panstiev severnej časti Trenčianskej stolice v 17. – 19. storočí',
  intro: 'Som historik a kurátor Kysuckého múzea. Venujem sa regionálnym dejinám severozápadného Slovenska, predovšetkým Kysuciam a okoliu Žiliny, v 17. až 19. storočí. Vždy ma zaujímali dejiny každodennosti – to, ako ľudia v minulosti žili. Naši predkovia. Chcel som ich život spracovať čo najpodrobnejšie, a preto som sa rozhodol skúmať ho prostredníctvom dôkladného archívneho výskumu. Tu nájdete moje štúdie, knihy, populárne články a videá na jednom mieste.',
  nav_home: 'Úvod', nav_works: 'Štúdie a články', nav_places: 'Obce', nav_periods: 'Obdobia', nav_videos: 'Videá', nav_books: 'Knihy', nav_about: 'O mne', nav_search: 'Hľadať',
  all_works: 'Všetky práce', by_type: 'Podľa typu', by_theme: 'Podľa témy', map_link: 'Mapa obcí', region: 'Kysuce', surroundings: 'Okolie a panstvá', regions: 'Regióny',
  latest: 'Najnovšie', featured: 'Výber z prác', themes: 'Témy', periods: 'Obdobia', places: 'Obce a lokality', types: 'Typy výstupov',
  works_count: (n: number) => `${n} ${n === 1 ? 'práca' : n >= 2 && n <= 4 ? 'práce' : 'prác'}`,
  filter_theme: 'Téma', filter_period: 'Obdobie', filter_place: 'Obec', filter_type: 'Typ', filter_any: 'všetko', filter_text: 'Filtrovať podľa názvu',
  reset: 'Zrušiť filtre', shown: (a: number, b: number) => `Zobrazených ${a} z ${b}`, no_results: 'Tejto kombinácii nezodpovedá žiadna práca. Skúste uvoľniť niektorý filter.',
  abstract: 'Abstrakt', keywords: 'Kľúčové slová', full_text: 'Plný text', cite: 'Citácia', copy: 'Kopírovať citáciu', copied: 'Citácia skopírovaná',
  bibtex: 'Stiahnuť BibTeX', editions: 'Ďalšie vydania a verzie', online: 'Čítať online', related: 'Súvisiace práce',
  status_inpress: 'v tlači', status_manuscript: 'rukopis', year_uncertain: 'rok nie je istý',
  rights_note: 'Plný text vyšiel v uvedenom periodiku alebo publikácii. Na tomto webe je k dispozícii abstrakt a bibliografický záznam.',
  no_abstract: 'Bibliografický záznam.',
  translation_missing: 'Plný text je zatiaľ dostupný len v slovenčine.', read_sk: 'Čítať v slovenčine',
  coauthors: 'Autori', publisher: 'Vydavateľ', pages: 'Rozsah', in: 'In',
  map_hint: 'Kliknite na obec – zobrazia sa práce, ktoré sa jej týkajú.',
  videos_intro: 'Na kanáli Zabudnuté dejiny Kysúc spracúvam výsledky vlastného výskumu do krátkych popularizačných videí.',
  channel: 'Kanál na YouTube', play: 'Prehrať video',
  books_intro: 'Monografie, ktorých som autorom, spoluautorom alebo zostavovateľom.',
  search_intro: 'Fulltextové vyhľadávanie v názvoch, abstraktoch a plných textoch článkov.',
  cv: 'Životopis', education: 'Vzdelanie', experience: 'Pracovné skúsenosti', stays: 'Študijné a výskumné pobyty', activities: 'Ďalšie aktivity',
  exhibitions: 'Výstavy', grants: 'Projekty a granty', bibliography: 'Bibliografia', bibliography_intro: 'Úplný zoznam publikačnej činnosti podľa kategórií evidencie.',
  download_bib: 'Stiahnuť celú bibliografiu (BibTeX)', contact: 'Kontakt', profiles: 'Profily',
  footer: 'Texty © Marián Liščák. Ak nie je uvedené inak, populárne články možno šíriť s uvedením autora a zdroja.',
  lang_switch: 'Jazyk', skip: 'Preskočiť na obsah', all: 'Všetky', more: 'Ďalšie práce', of_place: 'Práce o obci', of_theme: 'Téma', of_period: 'Obdobie',
  coming: 'Pripravované', author_of: 'autor', role_editor: 'zostavovateľ', refine: 'Spresniť filtrom',
};
type Dict = typeof sk;

const en: Dict = {
  hero_title: 'The forgotten history of Kysuce',
  hero_lead: 'Studies, books and articles on the villages, estates and people of north-western Slovakia in the 17th–19th centuries, drawn from urbaria, village accounts and court records.',
  search_ph: 'Village, surname, topic… e.g. Riečnica', search_btn: 'Search', quick: ['Brigands', 'Cholera', 'Taverns', 'Vlachs', 'Mayors'],
  browse_periods: 'Browse by period', latest_works: 'Latest works', show_all: 'Show all', books_n: (n: number) => `${n} books`,
  videos_title: 'Zabudnuté dejiny Kysúc on YouTube', videos_n: '134 videos (in Slovak)', cite_how: 'How to cite', all_n: (n: number) => `All works (${n})`,
  siteTitle: 'Marián Liščák – historian of Kysuce',
  tagline: 'Regional history of Kysuce, Varín and the estates of northern Trencsén County, 17th–19th centuries',
  intro: 'I am a historian and curator at the Kysuce Museum. My field is the regional history of north-western Slovakia, above all Kysuce and the Žilina area, from the 17th to the 19th century. I have always been drawn to the history of everyday life – how people lived in the past. Our ancestors. I wanted to reconstruct their lives in as much detail as possible, which is why I turned to thorough archival research. This site brings together my studies, books, popular articles and videos.',
  nav_home: 'Home', nav_works: 'Studies & articles', nav_places: 'Places', nav_periods: 'Periods', nav_videos: 'Videos', nav_books: 'Books', nav_about: 'About', nav_search: 'Search',
  all_works: 'All works', by_type: 'By type', by_theme: 'By topic', map_link: 'Map of places', region: 'Kysuce', surroundings: 'Surroundings & estates', regions: 'Regions',
  latest: 'Latest', featured: 'Selected works', themes: 'Topics', periods: 'Periods', places: 'Places', types: 'Output types',
  works_count: (n: number) => `${n} ${n === 1 ? 'work' : 'works'}`,
  filter_theme: 'Topic', filter_period: 'Period', filter_place: 'Place', filter_type: 'Type', filter_any: 'any', filter_text: 'Filter by title',
  reset: 'Clear filters', shown: (a: number, b: number) => `Showing ${a} of ${b}`, no_results: 'No work matches this combination. Try removing a filter.',
  abstract: 'Abstract', keywords: 'Keywords', full_text: 'Full text', cite: 'Citation', copy: 'Copy citation', copied: 'Citation copied',
  bibtex: 'Download BibTeX', editions: 'Other editions and versions', online: 'Read online', related: 'Related works',
  status_inpress: 'in press', status_manuscript: 'manuscript', year_uncertain: 'year uncertain',
  rights_note: 'The full text was published in the periodical or volume cited. This site provides the abstract and bibliographic record.',
  no_abstract: 'Bibliographic record.',
  translation_missing: 'The full text is currently available in Slovak only.', read_sk: 'Read in Slovak',
  coauthors: 'Authors', publisher: 'Publisher', pages: 'Pages', in: 'In',
  map_hint: 'Select a place to see the works about it.',
  videos_intro: 'On the channel Zabudnuté dejiny Kysúc (Forgotten History of Kysuce) I turn my research into short popular videos (in Slovak).',
  channel: 'YouTube channel', play: 'Play video',
  books_intro: 'Monographs I have written, co-written or edited.',
  search_intro: 'Full-text search across titles, abstracts and article texts.',
  cv: 'Curriculum vitae', education: 'Education', experience: 'Experience', stays: 'Research stays', activities: 'Other activities',
  exhibitions: 'Exhibitions', grants: 'Projects and grants', bibliography: 'Bibliography', bibliography_intro: 'Complete list of publications by the Slovak registration categories.',
  download_bib: 'Download full bibliography (BibTeX)', contact: 'Contact', profiles: 'Profiles',
  footer: 'Texts © Marián Liščák. Unless stated otherwise, popular articles may be shared with attribution.',
  lang_switch: 'Language', skip: 'Skip to content', all: 'All', more: 'More works', of_place: 'Works about', of_theme: 'Topic', of_period: 'Period',
  coming: 'Forthcoming', author_of: 'author', role_editor: 'editor', refine: 'Refine with filters',
};

const hu: Dict = { ...en,
  hero_title: 'A Kiszuca-vidék elfeledett története',
  hero_lead: 'Tanulmányok, könyvek és cikkek Északnyugat-Szlovákia falvairól, uradalmairól és lakóiról a 17–19. században, urbáriumok, községi számadások és bírósági iratok alapján.',
  search_ph: 'Település, családnév, téma… pl. Riečnica', search_btn: 'Keresés', quick: ['Haramiák', 'Kolera', 'Kocsmák', 'Vlachok', 'Falubírók'],
  browse_periods: 'Böngészés korszakok szerint', latest_works: 'Legújabb munkák', show_all: 'Összes megjelenítése', books_n: (n: number) => `${n} könyv`,
  videos_title: 'Zabudnuté dejiny Kysúc a YouTube-on', videos_n: '134 videó a csatornán (szlovákul)', cite_how: 'Hogyan idézzük', all_n: (n: number) => `Összes munka (${n})`,
  siteTitle: 'Liščák Marián – a Kiszuca-vidék történésze',
  tagline: 'Kiszuca, Varin és Trencsén vármegye északi uradalmainak története a 17–19. században',
  intro: 'A Kiszucai Múzeum történésze és muzeológusa vagyok. Északnyugat-Szlovákia regionális történetével foglalkozom a 17–19. században, elsősorban a Kiszuca-vidékkel és Zsolna környékével. Mindig is a mindennapok története érdekelt – az, hogyan éltek az emberek a múltban. Őseink. A lehető legrészletesebben akartam feldolgozni az életüket, ezért alapos levéltári kutatással próbálom megtenni. Itt egy helyen találhatók tanulmányaim, könyveim, ismeretterjesztő cikkeim és videóim.',
  nav_home: 'Kezdőlap', nav_works: 'Tanulmányok és cikkek', nav_places: 'Települések', nav_periods: 'Korszakok', nav_videos: 'Videók', nav_books: 'Könyvek', nav_about: 'Rólam', nav_search: 'Keresés',
  all_works: 'Összes munka', by_type: 'Típus szerint', by_theme: 'Téma szerint', map_link: 'Településtérkép', region: 'Kiszuca', surroundings: 'Környék és uradalmak', regions: 'Tájegységek',
  latest: 'Legújabb', featured: 'Válogatás', themes: 'Témák', periods: 'Korszakok', places: 'Települések', types: 'Típusok',
  works_count: (n: number) => `${n} munka`,
  filter_theme: 'Téma', filter_period: 'Korszak', filter_place: 'Település', filter_type: 'Típus', filter_any: 'mind', filter_text: 'Szűrés cím szerint',
  reset: 'Szűrők törlése', shown: (a: number, b: number) => `${b} munkából ${a} látható`, no_results: 'Ehhez a kombinációhoz nincs találat. Próbáljon meg egy szűrőt törölni.',
  abstract: 'Absztrakt', keywords: 'Kulcsszavak', full_text: 'Teljes szöveg', cite: 'Hivatkozás', copy: 'Hivatkozás másolása', copied: 'Hivatkozás másolva',
  bibtex: 'BibTeX letöltése', editions: 'További kiadások', online: 'Olvasás online', related: 'Kapcsolódó munkák',
  status_inpress: 'nyomdában', status_manuscript: 'kézirat', year_uncertain: 'az év bizonytalan',
  rights_note: 'A teljes szöveg a megjelölt folyóiratban vagy kötetben jelent meg. Itt az absztrakt és a bibliográfiai adatok érhetők el.',
  no_abstract: 'Bibliográfiai adatok.',
  translation_missing: 'A teljes szöveg egyelőre csak szlovákul érhető el.', read_sk: 'Olvasás szlovákul',
  coauthors: 'Szerzők', publisher: 'Kiadó', pages: 'Terjedelem', in: 'In',
  map_hint: 'Válasszon települést a kapcsolódó munkák megtekintéséhez.',
  videos_intro: 'A Zabudnuté dejiny Kysúc (A Kiszuca-vidék elfeledett története) csatornán saját kutatásaimat rövid ismeretterjesztő videókban mutatom be (szlovákul).',
  channel: 'YouTube-csatorna', play: 'Videó lejátszása',
  books_intro: 'Monográfiák, amelyeknek szerzője, társszerzője vagy szerkesztője vagyok.',
  search_intro: 'Teljes szövegű keresés a címekben, absztraktokban és cikkekben.',
  cv: 'Önéletrajz', education: 'Tanulmányok', experience: 'Szakmai tapasztalat', stays: 'Kutatóutak', activities: 'Egyéb tevékenység',
  exhibitions: 'Kiállítások', grants: 'Projektek és ösztöndíjak', bibliography: 'Bibliográfia', bibliography_intro: 'A publikációk teljes jegyzéke a szlovák nyilvántartási kategóriák szerint.',
  download_bib: 'A teljes bibliográfia letöltése (BibTeX)', contact: 'Kapcsolat', profiles: 'Profilok',
  footer: 'Szövegek © Liščák Marián.', lang_switch: 'Nyelv', skip: 'Ugrás a tartalomra', all: 'Mind', more: 'További munkák',
  of_place: 'Munkák a településről', of_theme: 'Téma', of_period: 'Korszak', coming: 'Előkészületben', author_of: 'szerző', role_editor: 'szerkesztő', refine: 'Szűkítés szűrőkkel',
};
const pl: Dict = { ...en,
  hero_title: 'Zapomniane dzieje Kisuc',
  hero_lead: 'Studia, książki i artykuły o wsiach, dobrach i ludziach północno-zachodniej Słowacji w XVII–XIX wieku, oparte na urbarzach, rachunkach gminnych i aktach sądowych.',
  search_ph: 'Wieś, nazwisko, temat… np. Riečnica', search_btn: 'Szukaj', quick: ['Zbójnicy', 'Cholera', 'Karczmy', 'Wołosi', 'Wójtowie'],
  browse_periods: 'Przeglądaj według okresu', latest_works: 'Najnowsze prace', show_all: 'Pokaż wszystkie', books_n: (n: number) => `${n} książek`,
  videos_title: 'Zabudnuté dejiny Kysúc na YouTube', videos_n: '134 filmy na kanale (po słowacku)', cite_how: 'Jak cytować', all_n: (n: number) => `Wszystkie prace (${n})`,
  siteTitle: 'Marián Liščák – historyk Kisuc',
  tagline: 'Dzieje regionalne Kisuc, Varína i dóbr północnej części komitatu trenczyńskiego w XVII–XIX wieku',
  intro: 'Jestem historykiem i kuratorem Muzeum Kisuckiego. Zajmuję się historią regionalną północno-zachodniej Słowacji w XVII–XIX wieku, przede wszystkim Kisucami i okolicami Żyliny. Zawsze interesowała mnie historia życia codziennego – to, jak ludzie żyli w przeszłości. Nasi przodkowie. Chciałem opisać ich życie jak najdokładniej, dlatego postanowiłem to zrobić poprzez szczegółowe badania archiwalne. W jednym miejscu znajdą tu Państwo moje studia, książki, artykuły popularnonaukowe i filmy.',
  nav_home: 'Strona główna', nav_works: 'Studia i artykuły', nav_places: 'Miejscowości', nav_periods: 'Okresy', nav_videos: 'Wideo', nav_books: 'Książki', nav_about: 'O mnie', nav_search: 'Szukaj',
  all_works: 'Wszystkie prace', by_type: 'Według typu', by_theme: 'Według tematu', map_link: 'Mapa miejscowości', region: 'Kisuce', surroundings: 'Okolice i dobra', regions: 'Regiony',
  latest: 'Najnowsze', featured: 'Wybrane prace', themes: 'Tematy', periods: 'Okresy', places: 'Miejscowości', types: 'Typy publikacji',
  works_count: (n: number) => `${n} ${n === 1 ? 'praca' : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? 'prace' : 'prac'}`,
  filter_theme: 'Temat', filter_period: 'Okres', filter_place: 'Miejscowość', filter_type: 'Typ', filter_any: 'wszystko', filter_text: 'Filtruj według tytułu',
  reset: 'Wyczyść filtry', shown: (a: number, b: number) => `Wyświetlono ${a} z ${b}`, no_results: 'Żadna praca nie spełnia tych kryteriów. Proszę usunąć któryś filtr.',
  abstract: 'Streszczenie', keywords: 'Słowa kluczowe', full_text: 'Pełny tekst', cite: 'Cytowanie', copy: 'Kopiuj cytowanie', copied: 'Skopiowano',
  bibtex: 'Pobierz BibTeX', editions: 'Inne wydania', online: 'Czytaj online', related: 'Powiązane prace',
  status_inpress: 'w druku', status_manuscript: 'rękopis', year_uncertain: 'rok niepewny',
  rights_note: 'Pełny tekst ukazał się w podanym czasopiśmie lub tomie. Tutaj dostępne są streszczenie i opis bibliograficzny.',
  no_abstract: 'Opis bibliograficzny.', translation_missing: 'Pełny tekst jest na razie dostępny tylko po słowacku.', read_sk: 'Czytaj po słowacku',
  coauthors: 'Autorzy', publisher: 'Wydawca', pages: 'Strony', in: 'W',
  map_hint: 'Wybierz miejscowość, aby zobaczyć prace na jej temat.',
  videos_intro: 'Na kanale Zabudnuté dejiny Kysúc (Zapomniane dzieje Kisuc) przedstawiam wyniki własnych badań w krótkich filmach popularnonaukowych (po słowacku).',
  channel: 'Kanał YouTube', play: 'Odtwórz film', books_intro: 'Monografie, których jestem autorem, współautorem lub redaktorem.',
  search_intro: 'Wyszukiwanie pełnotekstowe w tytułach, streszczeniach i artykułach.',
  cv: 'Życiorys', education: 'Wykształcenie', experience: 'Doświadczenie zawodowe', stays: 'Pobyty badawcze', activities: 'Inna działalność',
  exhibitions: 'Wystawy', grants: 'Projekty i granty', bibliography: 'Bibliografia', bibliography_intro: 'Pełny wykaz publikacji według słowackich kategorii ewidencji.',
  download_bib: 'Pobierz pełną bibliografię (BibTeX)', contact: 'Kontakt', profiles: 'Profile', footer: 'Teksty © Marián Liščák.',
  lang_switch: 'Język', skip: 'Przejdź do treści', all: 'Wszystkie', more: 'Więcej prac', of_place: 'Prace o miejscowości', of_theme: 'Temat', of_period: 'Okres',
  coming: 'W przygotowaniu', author_of: 'autor', role_editor: 'redaktor', refine: 'Zawęź filtrami',
};
const de: Dict = { ...en,
  hero_title: 'Die vergessene Geschichte der Kysuce',
  hero_lead: 'Studien, Bücher und Artikel über die Dörfer, Herrschaften und Menschen der Nordwestslowakei im 17.–19. Jahrhundert, aus Urbarien, Gemeinderechnungen und Gerichtsakten.',
  search_ph: 'Ort, Familienname, Thema… z. B. Riečnica', search_btn: 'Suchen', quick: ['Räuber', 'Cholera', 'Wirtshäuser', 'Walachen', 'Dorfrichter'],
  browse_periods: 'Nach Epoche durchsuchen', latest_works: 'Neueste Werke', show_all: 'Alle anzeigen', books_n: (n: number) => `${n} Bücher`,
  videos_title: 'Zabudnuté dejiny Kysúc auf YouTube', videos_n: '134 Videos auf dem Kanal (auf Slowakisch)', cite_how: 'So zitieren', all_n: (n: number) => `Alle Werke (${n})`,
  siteTitle: 'Marián Liščák – Historiker der Kysuce',
  tagline: 'Regionalgeschichte der Kysuce, Varíns und der Herrschaften im Norden des Komitats Trentschin, 17.–19. Jahrhundert',
  intro: 'Ich bin Historiker und Kurator des Kysuce-Museums. Mein Fachgebiet ist die Regionalgeschichte der Nordwestslowakei vom 17. bis zum 19. Jahrhundert, vor allem der Kysuce und der Umgebung von Žilina. Mich hat immer die Alltagsgeschichte interessiert – wie die Menschen in der Vergangenheit lebten. Unsere Vorfahren. Ich wollte ihr Leben so detailliert wie möglich erforschen und habe mich deshalb für gründliche Archivforschung entschieden. Hier finden Sie meine Studien, Bücher, populärwissenschaftlichen Artikel und Videos an einem Ort.',
  nav_home: 'Start', nav_works: 'Studien und Artikel', nav_places: 'Orte', nav_periods: 'Epochen', nav_videos: 'Videos', nav_books: 'Bücher', nav_about: 'Über mich', nav_search: 'Suche',
  all_works: 'Alle Arbeiten', by_type: 'Nach Typ', by_theme: 'Nach Thema', map_link: 'Ortskarte', region: 'Kysuce', surroundings: 'Umgebung und Herrschaften', regions: 'Regionen',
  latest: 'Neueste', featured: 'Ausgewählte Arbeiten', themes: 'Themen', periods: 'Epochen', places: 'Orte', types: 'Publikationstypen',
  works_count: (n: number) => `${n} ${n === 1 ? 'Arbeit' : 'Arbeiten'}`,
  filter_theme: 'Thema', filter_period: 'Epoche', filter_place: 'Ort', filter_type: 'Typ', filter_any: 'alle', filter_text: 'Nach Titel filtern',
  reset: 'Filter zurücksetzen', shown: (a: number, b: number) => `${a} von ${b} angezeigt`, no_results: 'Keine Arbeit entspricht dieser Auswahl. Entfernen Sie einen Filter.',
  abstract: 'Abstract', keywords: 'Schlagwörter', full_text: 'Volltext', cite: 'Zitation', copy: 'Zitation kopieren', copied: 'Zitation kopiert',
  bibtex: 'BibTeX herunterladen', editions: 'Weitere Ausgaben', online: 'Online lesen', related: 'Verwandte Arbeiten',
  status_inpress: 'im Druck', status_manuscript: 'Manuskript', year_uncertain: 'Jahr unsicher',
  rights_note: 'Der Volltext erschien in der angegebenen Zeitschrift bzw. im Sammelband. Hier stehen Abstract und bibliographische Angaben zur Verfügung.',
  no_abstract: 'Bibliographische Angaben.', translation_missing: 'Der Volltext liegt derzeit nur auf Slowakisch vor.', read_sk: 'Auf Slowakisch lesen',
  coauthors: 'Autoren', publisher: 'Verlag', pages: 'Umfang', in: 'In',
  map_hint: 'Wählen Sie einen Ort, um die zugehörigen Arbeiten zu sehen.',
  videos_intro: 'Auf dem Kanal Zabudnuté dejiny Kysúc (Vergessene Geschichte der Kysuce) stelle ich meine Forschung in kurzen Videos vor (auf Slowakisch).',
  channel: 'YouTube-Kanal', play: 'Video abspielen', books_intro: 'Monographien, die ich verfasst, mitverfasst oder herausgegeben habe.',
  search_intro: 'Volltextsuche in Titeln, Abstracts und Artikeln.',
  cv: 'Lebenslauf', education: 'Ausbildung', experience: 'Berufserfahrung', stays: 'Forschungsaufenthalte', activities: 'Weitere Tätigkeiten',
  exhibitions: 'Ausstellungen', grants: 'Projekte und Stipendien', bibliography: 'Bibliographie', bibliography_intro: 'Vollständiges Schriftenverzeichnis nach slowakischen Erfassungskategorien.',
  download_bib: 'Gesamte Bibliographie herunterladen (BibTeX)', contact: 'Kontakt', profiles: 'Profile', footer: 'Texte © Marián Liščák.',
  lang_switch: 'Sprache', skip: 'Zum Inhalt springen', all: 'Alle', more: 'Weitere Arbeiten', of_place: 'Arbeiten über', of_theme: 'Thema', of_period: 'Epoche',
  coming: 'In Vorbereitung', author_of: 'Autor', role_editor: 'Herausgeber', refine: 'Mit Filtern eingrenzen',
};

export const UI: Record<Lang, Dict> = { sk, en, hu, pl, de };
export const t = (lang: Lang) => UI[lang];

// Názvy taxonómií v tretích jazykoch (SK a EN sú v data/*.json)
export const TAX_EXTRA: Record<'hu' | 'pl' | 'de', { themes: Record<string, string>; periods: Record<string, string>; types: Record<string, string> }> = {
  hu: {
    themes: { hosp: 'Gazdaságtörténet', cirk: 'Egyháztörténet és szakrális emlékek', soc: 'Társadalomtörténet és mindennapok', slachta: 'Nemesség, uradalmak és igazgatás', doprava: 'Közlekedés és technika', vojny: 'Háborúk, hadsereg és emlékezet', pravo: 'Jog, igazságszolgáltatás és betyárvilág', pramene: 'Források, forráskiadások és muzeológia' },
    periods: { p17: '17. század', p18: '18. század', p1800: '1800–1848', p1848: '1848–1918', p1918: '1918 után' },
    types: { studia: 'Tanulmány', clanok: 'Cikk', kapitola: 'Könyvfejezet', kniha: 'Könyv', brozura: 'Füzet', edicia: 'Forráskiadás', video: 'Videó', ina: 'Egyéb' },
  },
  pl: {
    themes: { hosp: 'Historia gospodarcza', cirk: 'Historia Kościoła i zabytki sakralne', soc: 'Historia społeczna i codzienność', slachta: 'Szlachta, dobra i administracja', doprava: 'Komunikacja i technika', vojny: 'Wojny, wojsko i pamięć', pravo: 'Prawo, sądownictwo i zbójnictwo', pramene: 'Źródła, edycje i muzealnictwo' },
    periods: { p17: 'XVII wiek', p18: 'XVIII wiek', p1800: '1800–1848', p1848: '1848–1918', p1918: 'po 1918' },
    types: { studia: 'Studium', clanok: 'Artykuł', kapitola: 'Rozdział w monografii', kniha: 'Książka', brozura: 'Broszura', edicia: 'Edycja źródła', video: 'Wideo', ina: 'Inne' },
  },
  de: {
    themes: { hosp: 'Wirtschaftsgeschichte', cirk: 'Kirchengeschichte und Sakraldenkmäler', soc: 'Sozialgeschichte und Alltag', slachta: 'Adel, Herrschaften und Verwaltung', doprava: 'Verkehr und Technik', vojny: 'Kriege, Militär und Erinnerung', pravo: 'Recht, Justiz und Räuberwesen', pramene: 'Quellen, Editionen und Museumsarbeit' },
    periods: { p17: '17. Jahrhundert', p18: '18. Jahrhundert', p1800: '1800–1848', p1848: '1848–1918', p1918: 'nach 1918' },
    types: { studia: 'Studie', clanok: 'Artikel', kapitola: 'Buchkapitel', kniha: 'Buch', brozura: 'Broschüre', edicia: 'Quellenedition', video: 'Video', ina: 'Sonstiges' },
  },
};


// Doplnky pre úvodnú stránku a lokality (podľa jazyka)
export const PERIOD_SUB: Record<Lang, Record<string, string>> = {
  sk: { p17: '1600 – 1699', p18: '1700 – 1799', p1800: 'do revolúcie', p1848: 'do vzniku ČSR', p1918: '20. storočie' },
  en: { p17: '1600 – 1699', p18: '1700 – 1799', p1800: 'to the revolution', p1848: 'to 1918', p1918: '20th century' },
  hu: { p17: '1600 – 1699', p18: '1700 – 1799', p1800: 'a forradalomig', p1848: '1918-ig', p1918: '20. század' },
  pl: { p17: '1600 – 1699', p18: '1700 – 1799', p1800: 'do rewolucji', p1848: 'do 1918', p1918: 'XX wiek' },
  de: { p17: '1600 – 1699', p18: '1700 – 1799', p1800: 'bis zur Revolution', p1848: 'bis 1918', p1918: '20. Jahrhundert' },
};
export const THEME_HINTS: Record<Exclude<Lang, 'sk'>, Record<string, string>> = {
  en: { hosp: 'crafts, distilling, brewing, rafting, taverns, forests', cirk: 'churches, chapels, statues, crosses', soc: 'epidemics, famines, orphans, emigration, Jewish communities', slachta: 'estates, officials, village mayors, urbaria, self-government', doprava: 'railway, roads, bridges, photography', vojny: 'Kuruc rebels, recruitment, 1848/49, First World War', pravo: 'court cases, brigands, Forum Vicecomitis', pramene: 'archival sources, editions, Museum of the Kysuce Village' },
  hu: { hosp: 'mesterségek, szeszfőzés, sörfőzés, tutajozás, kocsmák, erdők', cirk: 'templomok, kápolnák, szobrok, keresztek', soc: 'járványok, éhínségek, árvák, kivándorlás, zsidó közösségek', slachta: 'uradalmak, tisztviselők, falubírók, urbáriumok, önkormányzat', doprava: 'vasút, utak, hidak, fényképészet', vojny: 'kurucok, toborzás, 1848/49, első világháború', pravo: 'bírósági ügyek, haramiák, Forum Vicecomitis', pramene: 'levéltári források, kiadások, Kiszucai Falu Múzeuma' },
  pl: { hosp: 'rzemiosło, gorzelnictwo, piwowarstwo, flisactwo, karczmy, lasy', cirk: 'kościoły, kaplice, rzeźby, krzyże', soc: 'epidemie, klęski głodu, sieroty, wychodźstwo, społeczności żydowskie', slachta: 'dobra, urzędnicy, wójtowie, urbarze, samorząd', doprava: 'kolej, drogi, mosty, fotografia', vojny: 'kuruci, werbunki, 1848/49, I wojna światowa', pravo: 'sprawy sądowe, zbójnicy, Forum Vicecomitis', pramene: 'źródła archiwalne, edycje, Muzeum Wsi Kisuckiej' },
  de: { hosp: 'Handwerk, Branntweinbrennerei, Brauwesen, Flößerei, Wirtshäuser, Wälder', cirk: 'Kirchen, Kapellen, Statuen, Kreuze', soc: 'Epidemien, Hungersnöte, Waisen, Auswanderung, jüdische Gemeinden', slachta: 'Herrschaften, Beamte, Dorfrichter, Urbarien, Selbstverwaltung', doprava: 'Eisenbahn, Straßen, Brücken, Fotografie', vojny: 'Kuruzen, Werbungen, 1848/49, Erster Weltkrieg', pravo: 'Gerichtsfälle, Räuber, Forum Vicecomitis', pramene: 'Archivquellen, Editionen, Museum des Kysuce-Dorfes' },
};
export const PLACE_TXT: Record<Lang, Record<string, string>> = {
  sk: {},
  en: { '(panstvo)': '(estate)', '(celý región)': '(whole region)', '(zatopená)': '(flooded)' },
  hu: { '(panstvo)': '(uradalom)', '(celý región)': '(az egész régió)', '(zatopená)': '(elárasztott)' },
  pl: { '(panstvo)': '(dobra)', '(celý región)': '(cały region)', '(zatopená)': '(zatopiona)' },
  de: { '(panstvo)': '(Herrschaft)', '(celý región)': '(ganze Region)', '(zatopená)': '(überflutet)' },
};
