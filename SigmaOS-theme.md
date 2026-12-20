# SigmaOS-theme

Wallust-style dynamic theme engine for SigmaOS — color model, built-in
presets (Catppuccin, Tokyo Night, Nord, Gruvbox), palette application
rendering CSS variables and Hyprland colors, and theme registry/cycling.

## Library

- `Color` — hex parse/format, xterm-256 index, relative luminance.
- `Theme` — named palette over `PALETTE_KEYS` slots; renders
  `css_vars()`, `hyprland_colors()`, and a 16-color `terminal_colors()`.
- `SigmaOSTheme` — registry with `register`/`apply`/`cycle`,
  `save_state`/`load_state` persistence under
  `~/.config/sigmaos/theme` (or `$SIGMAOS_THEME_FILE`).

## Bundled tools (`bin/`)

- `sigmaos-theme` — CLI front-end
- `sigmaos-theme-install` — install a theme package
- `sigmaos-theme-bg-switcher` / `-bg-current` — wallpaper background switch
- `sigmaos-theme-current` / `-reload` / `-system` — state helpers
- `sigmaos-wallpaper-set` — set wallpaper + derived theme

## See Also
- [Registry entry](Component-SigmaOS-theme)

- [SigmaOS-theme-engine](SigmaOS-theme-engine)
- [SigmaOS-theme-registry](SigmaOS-theme-registry)
- [SigmaOS-menu](SigmaOS-menu)
