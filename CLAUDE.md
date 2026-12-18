# Takt Labs site

Marketing site for Takt Labs: AI consulting and implementation for small,
owner-run businesses. Takt Labs is the company, Takt is the product (the app).
Tagline: "Run on rhythm."

## Stack and commands
- Astro (static output), TypeScript strict, plain CSS with brand tokens. No Tailwind.
- Node 22.23.4 or later (Astro 7 needs it; .nvmrc pins the version). In a fresh session or worktree, run `npm install` first.
- `npm run dev` local server · `npm run build` builds to dist/ · `npm run check` runs astro check
- `npm run parity` screenshots reference vs Astro pages at 360/1280, light/dark.
  Playwright uses the system Chrome (`channel: 'chrome'`); do not run
  `npx playwright install`, its download hosts are blocked in cloud sessions.
- Host: Cloudflare Pages (free plan), connected to this GitHub repo. Every branch gets a
  preview deployment; main becomes production. Build command `npm run build`, output `dist/`.
  No adapter for a static site. Previews stay behind Cloudflare Access until launch.
  Never run wrangler or any deploy CLI from a session.

## Where work happens
- Most sessions are Claude Code cloud sessions on GitHub, started from phone or desktop.
  Each session works on its own branch and ends with a pull request.
- Jonathan reviews on the pull request and the Cloudflare preview, often on a phone:
  keep PR descriptions short, lead with what changed and what to check.

## Layout
- src/layouts/Base.astro: head, header, footer, theme toggle (one layout for every page)
- src/components/: Cta, Tile, Card, Dial, Logo, scenes/<Name>.astro
- src/content/proof/: one file per proof page; src/pages/proof/[slug].astro renders them
- src/styles/tokens.css (brand tokens), global.css (ported site.css)
- src/scripts/site.ts: scene start/pause, pause button, thumbnail scaling, theme, audit form
- src/assets/brand/: logo kit SVGs, copied unchanged. Read-only.
- reference/: read-only source material, never built or deployed. See reference/README.md.
  reference/site-v2/ is the visual and copy source of truth.

## Brand rules
- Colors only from tokens: Deep Pine #1E3D34, Pine #2F5D50, Paper #F1ECDF,
  Copper #D9622B, Dune #B58A4F. Copper is for one call to action per screen,
  through Cta.astro only. Dune is decorative (hairlines, underlines).
  Shades site-v2 derives from these (panels, bands, cards, the darker CTA copper,
  scene colors) live in src/styles/tokens.css as named tokens with a source comment.
  No hex, rgb or named colors anywhere else in src/.
- Type (as in site-v2): Space Grotesk for headings and body; JetBrains Mono for
  labels, nav, numbers, breadcrumbs and code. Self-hosted from Fontsource.
- Logos: only kit SVGs via <Logo name="...">. Never redraw, retype, recolor or
  edit a mark. Use `onlight` on Paper, `ondark` on Deep Pine or Pine.
  The kit has 31 files: 29 marks plus 2 topo patterns (pattern/, not available
  through Logo). The kit files are canonical; site-v2's `_v2` copies are not used.
  Which topo pattern the site uses (kit file or site-v2's lighter stand-in) is still open.
- Every page must work at 360px and 1280px, light and dark.
- Scenes show their finished state without JavaScript and do not move under
  prefers-reduced-motion. Keep the pause button.
- Voice: a capable friend who has done this before. Plain, steady, a little dry.
- Takt Labs speaks as "we" everywhere ("We find the jobs..."), never "I". This
  applies to all site copy, metadata and alt text.

## Content rules
- Never invent clients, metrics, quotes or outcomes. Proof comes only from
  Nomadio, Advanture Season, AchieveIt (generic), Polk Wild Game and the
  Command Center, and only from facts in reference/build-sources/proof-inventory.md
  or inventory-b2b.md.
- AchieveIt stays generic ("a B2B software company"): no client names, no
  numbers, never the "26 to 12" stat, and do not name the employer.
- Prices are planning numbers and must read that way. The app must not read as live.
- When porting, keep copy word for word from reference/site-v2/. Copy changes are separate PRs.

## Workflow
- Plan before each phase or any change touching more than three files.
- Work on a branch and open a pull request. Never push to main, never merge.
- Before a pull request run /preflight.
- Never deploy, change DNS, connect a domain, wire the audit form, add
  analytics or publish anything. Those need Jonathan's explicit approval.
