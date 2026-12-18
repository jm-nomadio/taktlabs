#!/bin/bash
# Blocks edits to the logo kit and to read-only reference material.
path=$(jq -er '.tool_input.file_path // .tool_input.notebook_path // ""') || { echo "Blocked: unreadable hook input" >&2; exit 2; }
case "$path" in
  */src/assets/brand/*|src/assets/brand/*)
    echo "Blocked: logo kit files are never edited. Use <Logo name=...> with a kit file instead." >&2; exit 2 ;;
  */reference/*|reference/*)
    echo "Blocked: reference/ is read-only source material." >&2; exit 2 ;;
esac
exit 0
