// npm run parity [-- index.html services.html ...]
// Screenshots each site-v2 page next to its Astro port at 360 and 1280 px, light and
// dark, into parity/ (gitignored), with parity/index.html to compare them side by side.
// Run `npm run build` first: this serves dist/ as it is.
//
// site-v2 loads its fonts from Google Fonts. Those requests are answered locally with
// the same Fontsource files the Astro site uses, so both sides render with real fonts
// and nothing leaves the machine.
//
// Browser: PW_CHROMIUM_PATH if set, else Playwright's own Chromium (preinstalled in
// cloud sessions), else the system Chrome.
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile, stat } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, extname, normalize } from 'node:path';
import { chromium } from 'playwright';

const root = new URL('..', import.meta.url).pathname;
const REF = join(root, 'reference/site-v2');
const DIST = join(root, 'dist');
const OUT = join(root, 'parity');
const FONTS = {
  '/__fonts/sg.woff2': 'node_modules/@fontsource-variable/space-grotesk/files/space-grotesk-latin-wght-normal.woff2',
  '/__fonts/jbm.woff2': 'node_modules/@fontsource-variable/jetbrains-mono/files/jetbrains-mono-latin-wght-normal.woff2',
};

// site-v2 page -> Astro route. Pages not built yet are skipped.
const MAP = {
  'index.html': '/', 'services.html': '/services/', 'app.html': '/app/', 'about.html': '/about/',
  'audit.html': '/audit/', 'proof/index.html': '/proof/',
  ...Object.fromEntries(['advanture-season', 'business-rules', 'cash-forecast', 'command-center',
    'finance-agents', 'game-processor', 'marketing-agents', 'nomadio', 'quote-builder',
    'reporting-agents', 'small-builds', 'video-pipeline', 'websites']
    .map((s) => [`proof/${s}.html`, `/proof/${s}/`])),
};
const WIDTHS = [360, 1280];
const THEMES = ['light', 'dark'];

const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml',
  '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.json': 'application/json' };

function serve(dir) {
  const server = createServer(async (req, res) => {
    let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    let file = FONTS[path] ? join(root, FONTS[path]) : join(dir, normalize(path));
    if (!file.startsWith(dir) && !FONTS[path]) { res.writeHead(403).end(); return; }
    try {
      if ((await stat(file)).isDirectory()) file = join(file, 'index.html');
      res.writeHead(200, { 'content-type': TYPES[extname(file)] ?? 'application/octet-stream' });
      res.end(await readFile(file));
    } catch { res.writeHead(404).end('not found'); }
  });
  return new Promise((ok) => server.listen(0, '127.0.0.1', () => ok(server)));
}

async function launch() {
  if (process.env.PW_CHROMIUM_PATH) return chromium.launch({ executablePath: process.env.PW_CHROMIUM_PATH });
  try { return await chromium.launch(); } catch { return chromium.launch({ channel: 'chrome' }); }
}

if (!existsSync(DIST)) { console.error('parity: dist/ not found. Run npm run build first.'); process.exit(1); }

const wanted = process.argv.slice(2);
for (const w of wanted) if (!MAP[w]) { console.error(`parity: unknown site-v2 page "${w}". Known: ${Object.keys(MAP).join(', ')}`); process.exit(1); }
const pages = (wanted.length ? wanted : Object.keys(MAP))
  .filter((p) => existsSync(join(DIST, MAP[p], 'index.html')) || (console.log(`skip ${p}: ${MAP[p]} not built yet`), false));

const [refSrv, newSrv] = await Promise.all([serve(REF), serve(DIST)]);
const base = (s) => `http://127.0.0.1:${s.address().port}`;
const fontCss = (origin) => `
@font-face{font-family:"Space Grotesk";font-weight:300 700;font-display:block;src:url(${origin}/__fonts/sg.woff2) format("woff2")}
@font-face{font-family:"JetBrains Mono";font-weight:100 800;font-display:block;src:url(${origin}/__fonts/jbm.woff2) format("woff2")}`;

const browser = await launch();
await mkdir(OUT, { recursive: true });
const rows = [];
for (const page of pages) {
  const slug = page.replace(/\.html$/, '').replace(/\//g, '-');
  await mkdir(join(OUT, slug), { recursive: true });
  for (const width of WIDTHS) for (const theme of THEMES) {
    const shots = {};
    for (const [side, url] of [['ref', `${base(refSrv)}/${page}`], ['new', `${base(newSrv)}${MAP[page]}`]]) {
      const ctx = await browser.newContext({ viewport: { width, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
      await ctx.addInitScript((t) => { try { localStorage.setItem('takt-theme', t); } catch {} }, theme);
      await ctx.route('https://fonts.googleapis.com/**', (r) => r.fulfill({ contentType: 'text/css', body: fontCss(base(refSrv)) }));
      await ctx.route('https://fonts.gstatic.com/**', (r) => r.abort());
      const p = await ctx.newPage();
      await p.goto(url, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      const file = `${slug}/${width}-${theme}-${side}.png`;
      await p.screenshot({ path: join(OUT, file), fullPage: true });
      shots[side] = file;
      await ctx.close();
    }
    rows.push({ page, width, theme, ...shots });
    console.log(`${page} ${width} ${theme}`);
  }
}
await browser.close();
refSrv.close(); newSrv.close();

await writeFile(join(OUT, 'index.html'), `<!doctype html><meta charset="utf-8"><title>Parity</title>
<style>body{font:14px system-ui;margin:16px}figure{margin:0}section{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start;margin:0 0 32px}img{max-width:100%;border:1px solid #ccc}h2{grid-column:1/-1;margin:0}</style>
<p>Left: reference/site-v2. Right: Astro build.</p>
${rows.map((r) => `<section><h2>${r.page} · ${r.width}px · ${r.theme}</h2><figure><img src="${r.ref}" loading="lazy"></figure><figure><img src="${r.new}" loading="lazy"></figure></section>`).join('\n')}`);
console.log(`parity: ${rows.length} pairs in parity/index.html`);
