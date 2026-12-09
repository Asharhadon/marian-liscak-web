# Osobný web – PhDr. Marián Liščák, PhD.

Statický web (Astro 5) s portfóliom štúdií, článkov, kníh a videí o dejinách Kysúc. Obsah je v Markdown, hosting Vercel (zadarmo), platí sa len doména.

## Čo je v repozitári

| Cesta | Obsah |
|---|---|
| `src/content/works/*.md` | **169 diel** – jeden súbor = jedna práca (hlavička s metadátami + pri článkoch plný text) |
| `src/content/translations/en/*.md` | anglické preklady plných textov (11 článkov) |
| `src/data/places.json` | obce a súradnice pre mapu |
| `src/data/themes.json`, `periods.json`, `types.json` | 4 osi triedenia (témy, obdobia, typy; obce sú v places.json) |
| `src/data/cv.json`, `bibliography.json` | životopis a úplný zoznam publikácií podľa kategórií |
| `src/site.config.ts` | **doména, tretí jazyk, ORCID, e-mail** |
| `glossary.yaml` | glosár termínov SK → EN/HU/PL/DE pre preklady |
| `exports/orcid-import.bib` | BibTeX na import do ORCID (145 vydaných prác) |
| `exports/zenodo/` | koncepty záznamov pre Zenodo (JSON) + PDF článkov |
| `KONTROLA.md` | **čo treba pred spustením overiť** |
| `tools/` | skripty, ktorými bol katalóg vytvorený (len na referenciu) |

## Štruktúra webu

- URL: `/sk/…`, `/en/…`, voliteľne `/hu/` (alebo `/pl/`, `/de/`), všetky stránky majú `hreflang`.
- Menu sa generuje z obsahu: Štúdie a články ▾ (typy + témy), Obce ▾ (mega menu + mapa), Obdobia ▾, Videá, Knihy, O mne, Hľadať, SK/EN.
- Každá práca má vlastnú stránku s abstraktom, citáciou (kopírovanie), BibTeX, metaznačkami pre Google Scholar a schema.org.
- Fulltextové vyhľadávanie: Pagefind (generuje sa pri builde).
- Videá: pri každom builde sa stiahne zoznam najnovších videí z kanála @ZabudnutedejinyKysuc (RSS, bez API kľúča).

## Hosting (Vercel)

Web beží na Verceli (projekt `marian-liscak-web`), prepojený s týmto GitHub repozitárom: **každý commit do vetvy `main` web automaticky prebuduje a zverejní.**
Nastavenia buildu a presmerovania sú v `vercel.json`. Vlastnú doménu pridáte vo Verceli v *Settings → Domains* a nastavíte premennú `SITE_URL` (napr. `https://marianliscak.sk`).

## Lokálne (voliteľne)

```
npm install
npm run dev      # náhľad na http://localhost:4321/sk/
npm run build    # produkčný build + vyhľadávanie
```

## Ako pridať novú prácu

Skopírujte ľubovoľný súbor v `src/content/works/`, premenujte ho (názov = adresa) a upravte hlavičku:

```yaml
title: Názov článku
year: 2027
type: clanok          # studia | clanok | kapitola | kniha | edicia | video | ina
status: published     # published | inpress | manuscript (rukopis sa nezobrazí)
themes: [soc]         # hosp, cirk, soc, slachta, doprava, vojny, pravo, pramene
periods: [p1800]      # p17, p18, p1800, p1848, p1918
places: [nova-bystrica]
citation: 'LIŠČÁK, Marián: … In: …'
fullText: true        # plný text (pod hlavičkou) – len ak k nemu máte práva
```

Pri štúdiách doplňte `abstract`, `abstractEn`, `keywords`, `keywordsEn`. Anglický preklad plného textu vložte do `src/content/translations/en/<rovnaký-názov>.md`.
Po uložení (commit) Vercel web sám prebuduje.

## Tretí jazyk

V `src/site.config.ts` nastavte `third: 'hu'` (alebo `'pl'`, `'de'`). Rozhranie, menu a názvy tém sú v týchto jazykoch pripravené; preklady textov vkladajte do `src/content/translations/<jazyk>/`. Kým preklad chýba, stránka ukáže anglický abstrakt a odkaz na slovenský originál.

## ORCID a Zenodo

1. Registrácia ORCID → *Works → Add → Import BibTeX* → `exports/orcid-import.bib`.
2. Zenodo → *Log in with ORCID* → v ORCID povoliť DataCite auto-update.
3. Pre každý záznam v `exports/zenodo/` vytvorte nový upload, vyplňte podľa JSON (alebo použite Zenodo API), priložte PDF, skontrolujte práva (pozri `KONTROLA.md`) a až potom publikujte. Získané DOI doplňte do príslušného súboru v `src/content/works/` (pole `doi:`).
