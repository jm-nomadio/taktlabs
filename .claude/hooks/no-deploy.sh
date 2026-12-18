#!/bin/bash
# Blocks deploy CLIs (wrangler, vercel), pushes to main and force pushes.
# Those need Jonathan's approval. Previews come from the Cloudflare Git integration.
cmd=$(jq -er '.tool_input.command // ""') || { echo "Blocked: unreadable hook input" >&2; exit 2; }
if echo "$cmd" | grep -Eq '(^|[;&|(]|npx|dlx|exec|yarn|pnpm)[[:space:]]*(wrangler|vercel)(@[^[:space:]]*)?([[:space:]]|$)'; then
  echo "Blocked: deploy CLIs (wrangler, vercel) need Jonathan's approval. Push your branch and let the Cloudflare Git integration build a preview." >&2
  exit 2
fi
if echo "$cmd" | grep -Eq 'git[^|;&]*push[^|;&]*( main\b| master\b|:main\b|--force|-f\b)'; then
  echo "Blocked: pushes to main and force pushes need Jonathan's approval. Push your branch and open a pull request instead." >&2
  exit 2
fi
exit 0
