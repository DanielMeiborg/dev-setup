#!/usr/bin/env bash
# GNOME Console: Catppuccin Mocha livery, JetBrains Mono 11. Ubuntu GNOME (24.04+) or Arch.
set -e
cd "$(dirname "$0")"
if command -v apt >/dev/null; then
  sudo apt install -y gnome-console fonts-jetbrains-mono dconf-cli
elif command -v pacman >/dev/null; then
  sudo pacman -S --needed --noconfirm gnome-console ttf-jetbrains-mono dconf
fi
dconf load /org/gnome/Console/ < console.dconf
echo "Done. Restart Console (kgx)."
