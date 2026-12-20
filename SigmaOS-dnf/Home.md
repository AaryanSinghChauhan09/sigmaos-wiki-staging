# SigmaOS-dnf

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the dnf package manager. Delegates to the system's dnf while tracking installations in the SigmaOS solver database.

## Usage

```bash
# Install a package
sigmaos-dnf install <package>

# Remove a package
sigmaos-dnf remove <package>

# Search for a package
sigmaos-dnf search <query>

# Update system
sigmaos-dnf update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also
- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
- [Registry entry](../Component-SigmaOS-dnf)
- [Full component guide](../SigmaOS-dnf)
- [SigmaOS Home](../Home)

