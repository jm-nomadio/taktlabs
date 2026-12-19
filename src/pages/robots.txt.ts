import type { APIRoute } from 'astro';
import { LAUNCHED } from '../site.ts';

// Disallows everything until launch (src/site.ts), then allows all and points at the sitemap.
export const GET: APIRoute = ({ site }) => {
  const body = LAUNCHED
    ? `User-agent: *\nAllow: /\n\nSitemap: ${new URL('/sitemap.xml', site).href}\n`
    : 'User-agent: *\nDisallow: /\n';
  return new Response(body, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
};
