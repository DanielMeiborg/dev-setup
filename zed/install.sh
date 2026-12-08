#!/usr/bin/env bash
# Zed with settings + keymap, plus the fonts they use. Existing configs are backed up to *.bak.
# Extensions (Catppuccin, HTML, TOML) are installed by Zed itself on first start.
set -e
cd "$(dirname "$0")"

if command -v pacman >/dev/null; then
  sudo pacman -S --needed --noconfirm zed ttf-jetbrains-mono
elif command -v apt >/dev/null; then
  sudo apt install -y curl fontconfig fonts-jetbrains-mono
  command -v zed >/dev/null || [ -x "$HOME/.local/bin/zed" ] || curl -f https://zed.dev/install.sh | sh
fi

# Atkinson Hyperlegible Next has no distro package.
fonts="$HOME/.local/share/fonts/AtkinsonHyperlegibleNext"
base="https://raw.githubusercontent.com/google/fonts/main/ofl/atkinsonhyperlegiblenext"
mkdir -p "$fonts"
for f in 'AtkinsonHyperlegibleNext%5Bwght%5D.ttf' 'AtkinsonHyperlegibleNext-Italic%5Bwght%5D.ttf'; do
  curl -fsSL "$base/$f" -o "$fonts/${f//\%5Bwght%5D/[wght]}"
done
fc-cache -f "$fonts"

mkdir -p ~/.config/zed
for f in settings.json keymap.json; do
  [ -f ~/.config/zed/$f ] && cp ~/.config/zed/$f ~/.config/zed/$f.bak
  cp $f ~/.config/zed/$f
done
echo "Done."
