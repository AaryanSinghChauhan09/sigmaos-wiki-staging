# SigmaOS-aurutils

AUR helper utilities for SigmaOS, inspired by Arch Linux `aurutils`.

## Overview

`sigmaos-aurutils` provides utilities for working with the Arch User Repository (AUR), including dependency resolution and package building.

## Features

- **AUR interaction**: Query and download AUR packages
- **Dependency resolution**: Resolve AUR package dependencies
- **Batch operations**: Install multiple AUR packages
- **Git integration**: Clone and update AUR repositories

## Usage

```bash
# Search AUR
sigmaos-aurutils search <query>

# Install AUR package
sigmaos-aurutils install <package>

# Update all AUR packages
sigmaos-aurutils -Su

# List installed AUR packages
sigmaos-aurutils -Qm
```

## Commands

| Command | Description |
|---------|-------------|
| `-Ss` | Search AUR |
| `-S` | Install from AUR |
| `-Su` | Update AUR packages |
| `-Qm` | List AUR packages |
| `-Rns` | Remove AUR package |

## See Also
- [Registry entry](Component-SigmaOS-aurutils)
- [SigmaOS-yay](SigmaOS-yay)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-makepkg](SigmaOS-makepkg)
