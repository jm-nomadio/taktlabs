import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

// Every public page. Add a route here when a new one-off page is added; case studies come
// from the proof collection, as in src/pages/proof/[slug].astro. The 404 page is left out.
const PAGES = ['/', '/services/', '/app/', '/about/', '/audit/', '/proof/', '/proof/small-builds/', '/proof/websites/'];

export const GET: APIRoute = async ({ site }) => {
  const proof = (await getCollection('proof')).map((e) => `/proof/${e.id}/`);
  const urls = [...PAGES, ...proof].map((p) => `  <url><loc>${new URL(p, site).href}</loc></url>`);
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'content-type': 'application/xml; charset=utf-8' } });
};
