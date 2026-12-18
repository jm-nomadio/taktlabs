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
4. Write the PR description for a phone screen: what changed, what to check on
   the Cloudflare preview, and anything that needs Jonathan's decision. Under 12 lines.
