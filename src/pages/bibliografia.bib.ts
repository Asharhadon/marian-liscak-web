import type { APIRoute } from 'astro';
import { WORKS } from '../lib/data';
import { bibEntry } from '../lib/bibtex';
import { SITE } from '../site.config';
// Celá bibliografia (aj práce v tlači) – vhodné na import do ORCID / Zotero
export const GET: APIRoute = () => new Response(WORKS.filter(w => w.status !== 'manuscript' && w.type !== 'ina' || w.subtype === 'dizertačná práca').map(w => bibEntry(w, SITE.url)).join('\n'), { headers: { 'Content-Type': 'application/x-bibtex; charset=utf-8' } });
