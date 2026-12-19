// @ts-check
import { defineConfig } from 'astro/config';

// Static site, no adapter. reference/ is source material only: it sits outside
// src/ and public/, so Astro never builds it, and the dev server is told not to serve it.
export default defineConfig({
  // The production URL, used for canonical links, share tags and the sitemap.
  // Assumes the apex domain; change it here if the site launches on www.
  site: 'https://runontakt.com',
  output: 'static',
  vite: {
    server: {
      fs: {
        deny: ['.env', '.env.*', '*.{crt,pem}', '**/.git/**', '**/reference/**'],
      },
    },
  },
});
