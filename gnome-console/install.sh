#!/usr/bin/env bash
# GNOME Console (Flatpak, needs >= 47 for custom themes): Catppuccin Mocha livery, JetBrains Mono 11.
# Ubuntu's packaged Console (46) has no custom themes, hence Flathub.
set -e
cd "$(dirname "$0")"
if command -v apt >/dev/null; then
  sudo apt install -y flatpak fonts-jetbrains-mono
elif command -v pacman >/dev/null; then
  sudo pacman -S --needed --noconfirm flatpak ttf-jetbrains-mono
fi
flatpak remote-add --if-not-exists --user flathub https://dconf.flathub.org/repo/flathub.flatpakrepo 2>/dev/null \
  || flatpak remote-add --if-not-exists --user flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install -y --user flathub org.gnome.Console

# Flatpak apps read settings from a per-app keyfile, not the host dconf database.
d="$HOME/.var/app/org.gnome.Console/config/glib-2.0/settings"
mkdir -p "$d"
sed 's|^\[/\]|[org/gnome/Console]|' console.dconf > "$d/keyfile"

pkill kgx 2>/dev/null || true
echo "Done. Launch with: flatpak run org.gnome.Console"
