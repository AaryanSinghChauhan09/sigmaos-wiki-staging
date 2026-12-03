# Theming

SigmaOS themes live in `/usr/share/sigmaos/themes/<name>/` and switch the
whole desktop stack in one command.

## Usage

```sh
sigmaos-theme list          # list available themes
sigmaos-theme <name>        # apply a theme
sigmaos-theme reset         # restore the previous config backup
sigmaos-theme-picker        # interactive chooser (rofi/wofi/dmenu)
```

## What a theme contains

| File | Applies to |
|------|-----------|
| `hyprland.conf` | Hyprland session (colors, borders, gaps) |
| `style.css` | waybar stylesheet (Hyprland + Sway) |
| `theme.conf` | Toolkit layer manifest (optional) |

## theme.conf manifest

Flat `KEY=VALUE` pairs consumed by `sigmaos-theme`:

```ini
NAME=Tokyo Night
BG=#1a1b26
FG=#c0caf5
ACCENT=#7aa2f7
SURFACE=#24283b
ICON_THEME=Papirus-Dark
CURSOR_THEME=Adwaita
FONT=JetBrainsMono Nerd Font 11
TERMINAL=foot
```

`BG`/`FG` also drive the foot terminal palette; `ICON_THEME`,
`CURSOR_THEME`, and `FONT` are written to GTK `settings.ini` for both
gtk-3.0 and gtk-4.0, with dark mode preferred.

## Current themes

- `tokyo-night` — Tokyo Night (default)
- `catppuccin` — Catppuccin Mocha
- `gruvbox` — Gruvbox

KDE Plasma and i3 use their own toolkit theming; `sigmaos-theme`
currently targets the Hyprland/Sway (waybar) sessions.
