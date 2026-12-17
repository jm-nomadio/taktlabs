#!/bin/bash
# Blocks deploys, Vercel CLI account actions, pushes to main and force pushes.
# Those need Jonathan's approval. `vercel docs` and `vercel kb` (read-only docs search) are allowed.
cmd=$(jq -er '.tool_input.command // ""') || { echo "Blocked: unreadable hook input" >&2; exit 2; }
if echo "$cmd" | grep -Eq '(^|[;&|(]|npx|dlx|exec|yarn|pnpm)[[:space:]]*vercel(@[^[:space:]]*)?([[:space:]]|$)' && ! echo "$cmd" | grep -Eq 'vercel(@[^[:space:]]*)?[[:space:]]+(docs|kb)([[:space:]]|$)'; then
  echo "Blocked: the Vercel CLI (deploy, link, env, domains) needs Jonathan's approval. Push your branch and let the Git integration build a preview." >&2
  exit 2
fi
if echo "$cmd" | grep -Eq 'wrangler[^|;&]*(deploy|publish)|git[^|;&]*push[^|;&]*( main\b| master\b|:main\b|--force|-f\b)'; then
  echo "Blocked: deploys and pushes to main need Jonathan's approval. Push your branch and open a pull request instead." >&2
  exit 2
fi
exit 0
