import type { APIRoute } from 'astro';
import { PUBLIC } from '../../lib/data';
import { bibEntry } from '../../lib/bibtex';
import { SITE } from '../../site.config';
export function getStaticPaths() { return PUBLIC.map(w => ({ params: { id: w.id }, props: { w } })); }
export const GET: APIRoute = ({ props }) => new Response(bibEntry((props as any).w, SITE.url), { headers: { 'Content-Type': 'application/x-bibtex; charset=utf-8' } });
