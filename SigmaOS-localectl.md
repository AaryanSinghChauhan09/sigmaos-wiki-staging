# SigmaOS-localectl

Locale and keyboard configuration for SigmaOS.

## Description

SigmaOS component for managing system locale, keyboard layout, and console font settings. Provides CLI commands to set locale, keymap, and render configuration files.

## Features

- Locale configuration (LANG, LANGUAGE, LC_* variables)
- Keyboard layout configuration (vconsole, X11)
- Console font configuration
- Render locale.conf and vconsole.conf snippets
- JSON persistence at `$XDG_STATE_HOME/sigmaos/localectl.json` — written atomically (temp file + rename) with owner-only `0600` permissions

## Usage

```bash
# Set locale
sigmaos-localectl set-locale de_DE.UTF-8

# Set keymap
sigmaos-localectl set-keymap de

# Show current locale
sigmaos-localectl show-locale

# Show current keymap
sigmaos-localectl show-keymap

# Render locale.conf
sigmaos-localectl render-locale-conf

# Render vconsole.conf
sigmaos-localectl render-vconsole-conf

# Save config
sigmaos-localectl save
```

## Commands

- `set-locale <locale>` - Set system locale (e.g., en_US.UTF-8, de_DE.UTF-8)
- `set-keymap <keymap>` - Set keyboard layout (e.g., us, de, gb)
- `show-locale` - Display current locale settings
- `show-keymap` - Display current keyboard settings
- `render-locale-conf` - Render locale.conf content
- `render-vconsole-conf` - Render vconsole.conf content
- `save` - Save configuration to state file
- `load` - Load configuration from state file
- `path` - Show state file path

## Configuration

The component stores its state in `$XDG_STATE_HOME/sigmaos/localectl.json` (typically `~/.local/state/sigmaos/localectl.json`). This can be overridden with the `SIGMAOS_LOCALECTL_FILE` environment variable.

## Locale Variables

The component manages the following locale variables:
- `LANG` - Default locale
- `LANGUAGE` - Language list
- `LC_ADDRESS` - Address formatting
- `LC_COLLATE` - Collation order
- `LC_CTYPE` - Character classification
- `LC_IDENTIFICATION` - Locale identification
- `LC_MEASUREMENT` - Measurement units
- `LC_MESSAGES` - Message language
- `LC_MONETARY` - Monetary formatting
- `LC_NAME` - Name formatting
- `LC_NUMERIC` - Numeric formatting
- `LC_PAPER` - Paper size
- `LC_TELEPHONE` - Telephone formatting
- `LC_TIME` - Time/date formatting

## See Also
- [Registry entry](Component-SigmaOS-localectl)

- [SigmaOS-installer-config](SigmaOS-installer-config.md)
- [SigmaOS-pacman-keyring](SigmaOS-pacman-keyring.md)
