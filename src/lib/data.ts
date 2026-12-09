import places from '../data/places.json';
import themes from '../data/themes.json';
import periods from '../data/periods.json';
import types from '../data/types.json';
import titles from '../data/titles.json';
import { TAX_EXTRA, THEME_HINTS, PLACE_TXT, type Lang } from '../i18n/ui';

export type Work = {
  id: string; title: string; titleEn?: string; year: number; yearUncertain?: boolean;
  type: string; subtype?: string; status: 'published' | 'inpress' | 'manuscript';
  authors: string[]; role?: string; themes: string[]; periods: string[]; places: string[];
  citation?: string; editions: { citation: string; url?: string | null; code?: string }[];
  categoryCode?: string; container?: string; volume?: string; number?: string; pages?: string;
  publisher?: string; address?: string; pagesTotal?: number; isbn?: string; issn?: string; url?: string; doi?: string; youtube?: string;
  featured?: boolean; note?: string; needsCheck?: string; lang?: string; rights?: string; fullText?: boolean;
  abstract?: string; abstractEn?: string; keywords?: string[]; keywordsEn?: string[];
  Content?: any; translations: Partial<Record<Lang, { title?: string; Content: any }>>;
};

const mods = import.meta.glob('../content/works/*.md', { eager: true }) as Record<string, any>;
const trans = import.meta.glob('../content/translations/*/*.md', { eager: true }) as Record<string, any>;

export const WORKS: Work[] = Object.entries(mods).map(([p, m]) => {
  const id = p.split('/').pop()!.replace(/\.md$/, '');
  const w = { id, ...m.frontmatter, Content: m.frontmatter.fullText ? m.Content : null, translations: {} } as Work;
  for (const [tp, tm] of Object.entries(trans)) {
    const parts = tp.split('/'); const lang = parts[parts.length - 2] as Lang; const tid = parts.pop()!.replace(/\.md$/, '');
    if (tid === id) w.translations[lang] = { title: tm.frontmatter?.title, Content: tm.Content };
  }
  return w;
}).sort((a, b) => b.year - a.year || a.title.localeCompare(b.title, 'sk'));

// Na webe: vydané + v tlači (rukopisy sa negenerujú)
export const PUBLIC = WORKS.filter(w => w.status !== 'manuscript');

export const PLACES = places as Record<string, { sk: string; lat: number; lon: number; group: string }>;
export const THEMES = themes as Record<string, { sk: string; en: string; hint: string; color: string }>;
export const PERIODS = periods as Record<string, { sk: string; en: string; from: number; to: number }>;
export const TYPES = types as Record<string, { sk: string; en: string }>;

export function label(lang: Lang, kind: 'themes' | 'periods' | 'types', key: string): string {
  const src: any = kind === 'themes' ? THEMES : kind === 'periods' ? PERIODS : TYPES;
  if (lang === 'sk') return src[key]?.sk ?? key;
  if (lang === 'en') return src[key]?.en ?? key;
  return (TAX_EXTRA as any)[lang]?.[kind]?.[key] ?? src[key]?.en ?? key;
}
export const placeName = (k: string) => PLACES[k]?.sk ?? k;
export function placeL(k: string, lang: Lang): string {
  let n = PLACES[k]?.sk ?? k;
  for (const [a, b] of Object.entries(PLACE_TXT[lang] || {})) n = n.replace(a, b);
  return n;
}
export const hintOf = (lang: Lang, k: string) => lang === 'sk' ? THEMES[k]?.hint : (THEME_HINTS as any)[lang]?.[k] ?? THEMES[k]?.hint;

export function titleOf(w: Work, lang: Lang): string {
  if (lang === 'sk') return w.title;
  const tt = (titles as Record<string, Partial<Record<Lang, string>>>)[w.id]?.[lang];
  if (lang === 'en') return w.translations.en?.title || w.titleEn || tt || w.title;
  return w.translations[lang]?.title || tt || w.title;
}
export const hasTitle = (w: Work, lang: Lang) => lang === 'sk' || titleOf(w, lang) !== w.title || !!(w.titleEn && lang === 'en');
export function abstractOf(w: Work, lang: Lang) {
  if (lang === 'sk') return { text: w.abstract, kw: w.keywords, lang: 'sk' };
  if (w.abstractEn) return { text: w.abstractEn, kw: w.keywordsEn, lang: 'en' };
  return { text: w.abstract, kw: w.keywords, lang: 'sk' };
}
export const count = (pred: (w: Work) => boolean) => PUBLIC.filter(pred).length;
export const byPlace = (k: string) => PUBLIC.filter(w => w.places.includes(k));
export const usedPlaces = () => Object.keys(PLACES).filter(k => byPlace(k).length > 0);
