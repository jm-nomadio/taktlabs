# Takt Labs site

Marketing site for Takt Labs: AI consulting and implementation for small,
owner-run businesses. Takt Labs is the company, Takt is the product (the app).
Tagline: "Stop doing manual work."
Takt as in the Swiss clock-face timetable, where every connection is made and nothing is carried
by hand, with a nod to tact and tactical. Not the beat or rhythm meaning. The about page tells
the story (a family trip to Switzerland and its trains).

## Stack and commands
- Astro (static output), TypeScript strict, plain CSS with brand tokens. No Tailwind.
- Node 22.23.4 or later (Astro 7 needs it; .nvmrc pins the version). In a fresh session or worktree, run `npm install` first.
- `npm run dev` local server · `npm run build` builds to dist/ · `npm run check` runs astro check
- `npm run parity [-- index.html ...]` (after `npm run build`) screenshots site-v2 pages
  next to their Astro routes at 360/1280, light/dark, into parity/ (open parity/index.html).
  Pages not ported yet are skipped. Browser: Playwright's preinstalled Chromium in cloud
  sessions, the system Chrome (`channel: 'chrome'`) locally, or `PW_CHROMIUM_PATH`.
  Do not run `npx playwright install`; its download hosts are blocked in cloud sessions.
- Design tools (added 2026-12-21): the Impeccable skill (`/impeccable critique`, `audit`,
  `layout`, `animate`, `polish`, ...) in .claude/skills/impeccable/, and Anthropic's
  frontend-design guidance in .claude/skills/frontend-design/. `npm run detect -- <url>` runs
  Impeccable's detector against `npm run preview`. PRODUCT.md and DESIGN.md (repo root)
  describe the product and design system for those tools; CLAUDE.md and tokens.css win where
  they differ. Impeccable's edit hooks are left off on purpose (detect runs in /preflight);
  its telemetry stays off. The engine downloads from github.com on first run.
- Host: Cloudflare Pages (free plan), connected to this GitHub repo. Every branch gets a
  preview deployment; main becomes production. Build command `npm run build`, output `dist/`.
  No adapter for a static site. Previews stay behind Cloudflare Access, on
  `*.taktlabs-site-c6x.pages.dev` only: adding the bare pages.dev host locks the live site too.
  Never run wrangler or any deploy CLI from a session.

## Where work happens
- Most sessions are Claude Code cloud sessions on GitHub, started from phone or desktop.
  Each session works on its own branch and ends with a pull request.
- Jonathan reviews on the pull request and the Cloudflare preview, often on a phone:
  keep PR descriptions short, lead with what changed and what to check.

## Layout
- src/layouts/Base.astro: head, header, footer, theme toggle (one layout for every page)
- src/components/: Cta, Tile, Logo, SceneWrap, scenes/<Name>.astro (Board is the home hero)
- src/content/proof/: one YAML file per case study (schema in src/content.config.ts);
  src/pages/proof/[slug].astro renders them. The proof index, small builds, and websites
  are one-off pages in src/pages/proof/.
- src/styles/tokens.css (brand tokens), global.css (ported site.css)
- src/scripts/site.ts: scene start/pause, pause button, thumbnail scaling, theme, audit form
- functions/api/audit.ts: the audit form's Pages Function (D1 save, then pluggable senders in
  functions/_lib/senders/); migrations/ has the D1 schema; tests/ has `npm test`. See README.
  The visitor's confirmation email is a Brevo template edited in Brevo; email/audit-autoreply.html
  is only its starting design.
- src/site.ts: the `LAUNCHED` switch (noindex and robots.txt). src/pages/robots.txt.ts and
  sitemap.xml.ts build those files; 404.astro is the not-found page.
- public/_headers: security headers and CSP for Cloudflare Pages. New outside hosts go in the CSP.
- public/og.png and apple-touch-icon.png: made by `npm run og` (scripts/og-image.mjs) from the
  kit and tokens. Re-run after a tagline or kit change, and retake src/assets/shots/ (the
  Websites tile's screenshots of the home page) after a hero change.
- src/assets/brand/: logo kit SVGs, copied unchanged. Read-only.
- reference/: source material, never built or deployed, and read-only unless Jonathan directs a
  change (as with the brand book's tagline). See reference/README.md.
  reference/site-v2/ is the visual and copy source of truth.

## Brand rules
- Colors come only from src/styles/tokens.css. Brand core: Deep Pine #1E3D34,
  Pine #2F5D50, Paper #F1ECDF, Copper #D9622B, Dune #B58A4F. The extra shades
  site-v2 uses (panels, bands, cards, the darker CTA copper, and scene colors) are
  named tokens there, each with a comment saying where it came from. No loose hex,
  rgb, or named colors anywhere else in src/.
- Copper is for one call to action per screen, through Cta.astro only. The CTA fill
  is the darker copper `--cta` (#BD4F1A, hover `--cta-h` #A94316) with a white label
  `--cta-ink`: a deliberate exception to the brand colors, 4.89:1 contrast.
  Never two primary (copper) buttons on one screen or side by side. Every other
  button, including fake buttons inside scenes and mockups, is Deep Pine with a
  Paper label (like `.btn` and `.btn2`), never `--cta` or `--copper`.
  Dune is decorative (hairlines, underlines).
- Type (as in site-v2): Space Grotesk for headings and body; JetBrains Mono for
  labels, numbers, and code (also nav and breadcrumbs). Both self-hosted from
  Fontsource npm packages; nothing loads from Google Fonts. site-v2 rules that set
  labels or numbers to Space Grotesk (prices, times, tool labels, and form labels) are
  switched to JetBrains Mono (decided 2026-12-19).
- Logos: only kit SVGs via <Logo name="...">. Never redraw, retype, recolor, or
  edit a mark. Use `onlight` on Paper, `ondark` on Deep Pine or Pine.
  The kit is 31 files: 29 marks plus 2 topo patterns (pattern/, not available
  through Logo), all in src/assets/brand/. The kit files are canonical.
  site-v2's `_v2` logo copies and topo stand-ins in reference/site-v2/assets/ are
  superseded: kept only so the reference pages render, never copied into src/.
  The badge and `takt_logo_stacked_tagline_*` files still carry the retired "Run on rhythm":
  don't use them until they're reissued.
- Topo pattern: the kit files `takt_topo_onlight` and `takt_topo_ondark`, unchanged,
  through `--topo` in global.css (decided 2026-12-18). `.topo::before` fades it out from
  the top-right corner with a radial mask at 55% opacity, so it stays clear of body copy
  as the brand book asks (decided 2026-12-19).
- Theme: follows the device setting until the visitor uses the toggle, then the choice
  is remembered (`takt-theme` in localStorage). Without JavaScript the device setting
  applies and the toggle is hidden. (site-v2 always started light; this is deliberate.)
- Every page must work at 360px and 1280px, light and dark.
- global.css is site-v2's site.css ported rule for rule, in the same order. Keep it that
  way: fix differences in place rather than adding override layers on top.
- Design may now go beyond site-v2 (decided 2026-12-21, the v3 home page). Edit ported rules
  in place and mark them `/* v3 */`; new components go in the v3 block at the end of
  global.css. The home page's signature is the Takt timetable: the split-flap board of the day's
  jobs beside the headline (scenes/Board.astro, run by site.ts) and the route of stops in the steps.
- Scenes show their finished state without JavaScript and do not move under
  prefers-reduced-motion. Keep the pause button, except on the home hero board, where
  Jonathan removed it (decided 2026-12-22); it still stops off screen and under reduced motion.
- Voice: a capable friend who has done this before. Plain, steady, a little dry.
- Always use the Oxford comma ("quotes, follow-ups, and answers"), in site copy, metadata,
  PR descriptions, and docs (decided 2026-12-20).
- Takt Labs speaks as "we" everywhere ("We find the jobs..."), never "I". This
  applies to all site copy, metadata, and alt text.

## Content rules
- Never invent clients, metrics, quotes, or outcomes. Proof comes only from
  Nomadio, Advanture Season, AchieveIt (generic), Polk Wild Game, and the
  Command Center, and only from facts in reference/build-sources/proof-inventory.md
  or inventory-b2b.md.
- AchieveIt stays generic ("a B2B software company"): no client names, no
  numbers, never the "26 to 12" stat, and do not name the employer.
- Prices are planning numbers and must read that way. The app must not read as live.
  Custom work shows planning ranges on Services ("What it costs"), drawn from what similar
  providers charge, with a fixed written quote after the audit (decided 2026-12-22).
- Takt Labs is Jonathan working directly with a handful of clients at a time; replies within one
  business day; the audit is a 30-minute call plus a short written summary that recommends a
  direction, not a step-by-step blueprint (decided 2026-12-22). Public contact: hello@runontakt.com.
- Ownership (decided 2026-12-22): clients own their data and what is built in their accounts;
  Takt Labs keeps its reusable templates and methods. Website hosting and hand-over terms are
  still open: don't state them on the site until Jonathan decides.
- Proof reads as finished work (decided 2026-12-22): no stage or status labels ("pilot",
  "in progress", "launched"), and no draft notes ("Written for this page."). Each "The problem"
  line is our summary, so it shows without quote marks and in the third person. A real
  customer quote needs a source in the inventories.
- When porting, keep copy word for word from reference/site-v2/. Copy changes are separate PRs.

## Workflow
- Jonathan's direct feedback overrides these rules. When he changes a brand or copy decision,
  apply it everywhere it lives (site copy, CLAUDE.md, the brand book) in the same PR.
- Plan before each phase or any change touching more than three files.
- Work on a branch and open a pull request. Never push to main, never merge.
- Before a pull request run /preflight.
- Never deploy, change DNS, connect a domain, wire the audit form, add
  analytics, or publish anything. Those need Jonathan's explicit approval.
  Exception (decided 2026-12-20): Cloudflare setup (D1, Turnstile, Pages variables, DNS
  records, redirect rules) may be done through a scoped API token Jonathan saves for the
  session, never by wrangler. Read before each write and show him existing records before
  deleting any. Signing up for anything and Brevo keys stay his.
  The audit form is fully on since 2026-12-20: D1, Turnstile, and Brevo (emails and contacts).
- Launched 2026-12-20 at runontakt.com (`LAUNCHED` is true). Setting it back, or changing the
  domain, needs his say-so.
