#!/usr/bin/env bash
# Usage: install.sh [target-dir] [--force]   (default target: ~/.claude/skills)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
target="$HOME/.claude/skills"; force=0
for a in "$@"; do
  case "$a" in --force) force=1 ;; *) target="$a" ;; esac
done
dst="$target/kmd-ba-po"
if [ -e "$dst" ]; then
  [ "$force" = 1 ] || { echo "$dst already exists. Re-run with --force to replace it." >&2; exit 1; }
  rm -rf "$dst"
fi
mkdir -p "$target"
cp -R "$here/skills/ba-po" "$dst"
find "$dst" -type d -name __pycache__ -prune -exec rm -rf {} +
echo "Installed KMD BA-PO to $dst"
