# Development Setup

This repository includes an install script and two Docker Containers (Ubuntu and Manjaro) to install some tools I commonly use in the terminal.
These include:
- zsh
- ohmyzsh
- zsh-syntax-highlighting
- zsh-autosuggestions
- spaceship
- zoxide
- nvchad
- tmux

It is meant to be a quick way to install a proper setup in a fresh vm or container. As it simply overrides every existing config it encounters, it should not be used on your main system.

It currently supports apt and pacman as package managers. It requires sudo, git and curl and base-devel/build-essential to be installed on the system. It should not be run as root but requires sudo privileges.

## curl-sh
```sh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/DanielMeiborg/dev-setup/main/install.sh)"
```

## Optional, separate from install.sh
- `gnome-console/install.sh`: GNOME Console from Flathub (>= 47 for custom themes) with Catppuccin Mocha colors and JetBrains Mono. Assumes a desktop session.
- `claude-code/install.sh`: Claude Code `settings.json` and Catppuccin themes into `~/.claude`. No credentials, skills or plugins included.
- `claude-code/loop-guard/install.py`: hook and CLAUDE.md rules that stop weak self-hosted models from repeating the same tool call. Run it after `claude-code/install.sh`, which overwrites `settings.json`.
- `zed/install.sh`: Zed `settings.json` and `keymap.json` into `~/.config/zed`, with JetBrains Mono and Atkinson Hyperlegible Next. Keybindings assume a German keyboard.
