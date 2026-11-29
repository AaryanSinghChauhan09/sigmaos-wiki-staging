# SigmaOS-omarchy-menu

Application launcher for SigmaOS, inspired by Omarchy's menu system.

## Overview

`sigmaos-omarchy-menu` provides a unified menu interface for launching applications, managing system settings, and accessing power options. Uses `fzf` for fuzzy selection.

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
sigmaos-omarchy-menu

# Direct to specific menu
sigmaos-omarchy-menu --apps
sigmaos-omarchy-menu --system
sigmaos-omarchy-menu --settings
sigmaos-omarchy-menu --power
sigmaos-omarchy-menu --theme
sigmaos-omarchy-menu --update
```

## Requirements

- `fzf` - Fuzzy finder for menu selection
- SigmaOS tools (optional but recommended)

## See Also
- [[SigmaOS-theme-picker]]
- [[SigmaOS-update-system]]
- [[SigmaOS-system-profile]]
