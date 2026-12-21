---
name: preflight
description: Checks to run before opening or updating a pull request on the Takt site.
disable-model-invocation: true
---
1. `npm run check` and `npm run build`. Fix every error before going on.
2. If any copy, proof content, page, component or style changed, run the
   proof-checker and brand-reviewer subagents on the changed files and fix what they report.
3. If pages or styles changed and `npm run parity` exists, run it for the changed
   pages and list any visual differences from reference/site-v2/.
4. If pages or styles changed, run the design detector on each changed page against
   `npm run preview` (port 4321), at desktop and phone widths:
   `npm run detect -- http://localhost:4321/<page>` and
   `npm run detect -- --viewport 360x800 http://localhost:4321/<page>`.
   Fix new findings or say in the PR why one stays. Findings already on main (the
   belt marquee and the scene-tint contrast notes) are known; don't add more.
5. Write the PR description for a phone screen: what changed, what to check on
   the Cloudflare preview, and anything that needs Jonathan's decision. Under 12 lines.
