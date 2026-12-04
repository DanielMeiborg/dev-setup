#!/usr/bin/env bash
# Copies Claude Code settings + Catppuccin themes into ~/.claude (backs up an existing settings.json).
set -e
cd "$(dirname "$0")"
mkdir -p ~/.claude/themes
[ -f ~/.claude/settings.json ] && cp ~/.claude/settings.json ~/.claude/settings.json.bak
cp settings.json ~/.claude/settings.json
cp themes/*.json ~/.claude/themes/
echo "Done."
