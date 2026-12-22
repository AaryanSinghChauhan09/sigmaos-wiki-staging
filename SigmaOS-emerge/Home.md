# SigmaOS-emerge

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

Gentoo emerge wrapper for SigmaOS. Delegates to the system's emerge (Portage) while tracking installs in the SigmaOS solver DB. Supports install, remove, and search actions. Honors USE flags via the system's make.conf.

## Usage

```bash
# Install a package
sigmaos-emerge install <package>

# Remove a package
sigmaos-emerge remove <package>

# Search for a package
sigmaos-emerge search <query>

# Update system
sigmaos-emerge update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also
- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
- [Registry entry](../Component-SigmaOS-emerge)
- [Full component guide](../SigmaOS-emerge)
- [SigmaOS Home](../Home)

