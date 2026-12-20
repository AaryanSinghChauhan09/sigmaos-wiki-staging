# SigmaOS-pacman

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the Arch Linux pacman package manager. Delegates to the system's pacman while tracking installations in the SigmaOS solver database. Generates `/etc/pacman.d/sigmaos.conf` with core/extra mirrors when needed.

## Usage

```bash
# Install a package
sigmaos-pacman install <package>

# Remove a package
sigmaos-pacman remove <package>

# Search for a package
sigmaos-pacman search <query>

# Update system
sigmaos-pacman update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also
- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
- [Registry entry](../Component-SigmaOS-pacman)
- [Full component guide](../SigmaOS-pacman)
- [SigmaOS Home](../Home)

