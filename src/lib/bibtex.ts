import type { Work } from './data';
const esc = (s: string) => s.replace(/[{}]/g, '').replace(/&/g, '\\&').replace(/%/g, '\\%');
export function bibKey(w: Work) { return `liscak${w.year}${w.id.replace(/[^a-z0-9]/g, '').slice(0, 18)}`; }
export function bibEntry(w: Work, siteUrl: string): string {
  const type = w.type === 'kniha' ? 'book' : w.type === 'brozura' ? 'booklet' : w.type === 'kapitola' ? 'incollection' : w.type === 'ina' && w.subtype === 'dizertačná práca' ? 'phdthesis' : w.type === 'ina' && w.subtype === 'bakalárska práca' ? 'mastersthesis'
    : (w.type === 'studia' && w.volume) || w.categoryCode === 'AED' || w.categoryCode === 'BDF' ? 'article' : w.type === 'studia' ? 'incollection' : 'misc';
  const f: Record<string, string | undefined> = {
    author: w.authors.map(a => a.replace(/\s*\(a kol\.\)/, '')).join(' and '),
    title: w.title, year: String(w.year), language: 'slovak',
  };
  if (type === 'article') { f.journal = w.container; f.volume = w.volume; f.number = w.number; f.pages = w.pages?.replace('–', '--'); f.issn = w.issn; }
  if (type === 'incollection') { f.booktitle = w.container; f.pages = w.pages?.replace('–', '--'); f.isbn = w.isbn; f.publisher = w.publisher; }
  if (type === 'book') { f.publisher = w.publisher; f.address = w.address; f.isbn = w.isbn; f.pagetotal = w.pagesTotal ? String(w.pagesTotal) : undefined; }
  if (type === 'phdthesis') { f.school = w.publisher; f.address = w.address; }
  if (type === 'mastersthesis') { f.school = w.publisher; f.address = w.address; f.type = "Bakalárska práca"; }
  if (type === 'misc') { f.howpublished = w.container; }
  f.url = w.url || `${siteUrl.replace(/\/$/, '')}/sk/prace/${w.id}/`;
  if (w.doi) f.doi = w.doi;
  if (w.abstract) f.abstract = w.abstract;
  if (w.keywords) f.keywords = w.keywords.join(', ');
  if (w.status !== 'published') f.note = w.status === 'inpress' ? 'v tlači' : 'rukopis';
  const body = Object.entries(f).filter(([, v]) => v).map(([k, v]) => `  ${k} = {${esc(v!)}}`).join(',\n');
  return `@${type}{${bibKey(w)},\n${body}\n}\n`;
}
