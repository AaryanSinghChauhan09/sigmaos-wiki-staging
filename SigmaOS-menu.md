# SigmaOS-menu

Application launcher for SigmaOS, inspired by Omarchy's menu system.

## Overview

`sigmaos-menu` provides a unified menu interface for launching applications, managing system settings, and accessing power options. Uses `fzf` for fuzzy selection.

## Features

- **Application launcher**: Browse and launch installed applications
- **System menu**: Access system tools and utilities
- **Settings menu**: Quick access to system settings
- **Power menu**: Reboot, shutdown, suspend, etc.
- **Theme selector**: Switch between SigmaOS themes
- **Update checker**: Check for system updates

## Usage

```bash
# Show main menu
sigmaos-menu

# Direct to specific menu
sigmaos-menu --apps
sigmaos-menu --system
sigmaos-menu --settings
sigmaos-menu --power
sigmaos-menu --theme
sigmaos-menu --update
```

## Requirements

- `fzf` - Fuzzy finder for menu selection
- SigmaOS tools (optional but recommended)

## See Also
- [Registry entry](Component-SigmaOS-menu)
- [[SigmaOS-theme-picker]]
- [SigmaOS-update-system](SigmaOS-update-system)
- [SigmaOS-system-profile](SigmaOS-system-profile)
