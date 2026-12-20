// Renders the site-wide share image (public/og.png, 1200x630), the iPhone home-screen
// icon (public/apple-touch-icon.png, 180x180), and the email logo
// (public/email/takt-logo-ondark.png, 482x100, transparent, shown at 193px in emails) from the
// logo kit, the topo pattern, and the brand tokens. Run `npm run og` after changing the tagline or the kit, and commit the PNGs.
// Kit files are used unchanged; this only rasterizes them.
// Browser: PW_CHROMIUM_PATH if set, else Playwright's Chromium, else the system Chrome.
import { readFile, writeFile, mkdtemp, mkdir } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { chromium } from 'playwright';

const root = new URL('..', import.meta.url).pathname;
const file = (p) => 'file://' + join(root, p);

// Copy for the share image: the tagline and the footer's one-line description.
const HEADLINE = 'Stop doing manual work.';
const SUBLINE = 'AI consulting and implementation for small, owner-run businesses.';
const URL_TEXT = 'runontakt.com';

const tokens = await readFile(join(root, 'src/styles/tokens.css'), 'utf8');
const token = (name) => {
  const m = tokens.match(new RegExp(`--${name}:\\s*([^;]+);`));
  if (!m) throw new Error(`token --${name} not found in tokens.css`);
  return m[1].trim();
};
const c = { pine: token('deep-pine'), paper: token('paper'), dune: token('dune') };

const fonts = `
@font-face{font-family:SG;src:url(${file('node_modules/@fontsource-variable/space-grotesk/files/space-grotesk-latin-wght-normal.woff2')}) format('woff2');font-weight:300 700}
@font-face{font-family:JBM;src:url(${file('node_modules/@fontsource-variable/jetbrains-mono/files/jetbrains-mono-latin-wght-normal.woff2')}) format('woff2');font-weight:100 800}`;

const og = `<!doctype html><html><head><style>${fonts}
html,body{margin:0}
.card{position:relative;width:1200px;height:630px;overflow:hidden;background:${c.pine};color:${c.paper};font-family:SG}
.topo{position:absolute;inset:0;background:url(${file('src/assets/brand/pattern/takt_topo_ondark.svg')}) right top/1250px auto no-repeat;opacity:.5;
  -webkit-mask:radial-gradient(farthest-side at 100% 0,#000 35%,transparent 100%)}
.in{position:absolute;left:80px;top:72px;right:80px;bottom:72px;display:flex;flex-direction:column}
.logo{width:290px;height:auto}
h1{margin:auto 0 0;font-weight:700;font-size:92px;line-height:1;letter-spacing:-.02em;max-width:900px}
p{margin:26px 0 0;font-size:28px;line-height:1.35;opacity:.85;max-width:1040px}
.url{margin-top:40px;padding-top:18px;border-top:2px solid ${c.dune};align-self:flex-start;font:500 24px/1 JBM;letter-spacing:.02em}
</style></head><body><div class="card"><div class="topo"></div><div class="in">
<img class="logo" src="${file('src/assets/brand/lockup/takt_logo_horizontal_ondark.svg')}" alt="">
<h1>${HEADLINE}</h1><p>${SUBLINE}</p><div class="url">${URL_TEXT}</div>
</div></div></body></html>`;

// iOS masks the icon itself and fills transparent corners with black, so the kit tile sits on
// Deep Pine to keep the corners in colour.
const icon = `<!doctype html><html><head><style>html,body{margin:0;background:${c.pine}}img{display:block;width:180px;height:180px}</style></head>
<body><img src="${file('src/assets/brand/app-icon/takt_appicon_deep.svg')}" alt=""></body></html>`;

// Email apps don't show SVG, so the kit lockup goes out as a PNG (used by email/audit-autoreply.html).
const emailLogo = `<!doctype html><html><head><style>html,body{margin:0;background:transparent}img{display:block;width:482px;height:100px}</style></head>
<body><img src="${file('src/assets/brand/lockup/takt_logo_horizontal_ondark.svg')}" alt=""></body></html>`;

async function launch() {
  if (process.env.PW_CHROMIUM_PATH) return chromium.launch({ executablePath: process.env.PW_CHROMIUM_PATH });
  try { return await chromium.launch(); } catch { return chromium.launch({ channel: 'chrome' }); }
}

const dir = await mkdtemp(join(tmpdir(), 'og-'));
const browser = await launch();
await mkdir(join(root, 'public', 'email'), { recursive: true });
for (const [name, html, w, h] of [['og.png', og, 1200, 630], ['apple-touch-icon.png', icon, 180, 180], ['email/takt-logo-ondark.png', emailLogo, 482, 100]]) {
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  const src = join(dir, name.replace('/', '_') + '.html');
  await writeFile(src, html);
  await page.goto('file://' + src);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: join(root, 'public', name), clip: { x: 0, y: 0, width: w, height: h }, omitBackground: name.startsWith('email/') });
  await page.close();
  console.log('og: wrote public/' + name);
}
await browser.close();
