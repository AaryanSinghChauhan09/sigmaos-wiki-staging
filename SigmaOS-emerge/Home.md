# SigmaOS-emerge

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the emerge package manager. Delegates to the system's emerge while tracking installations in the SigmaOS solver database.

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

