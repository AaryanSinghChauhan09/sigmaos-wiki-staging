# SigmaOS-zypper

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the zypper package manager. Delegates to the system's zypper while tracking installations in the SigmaOS solver database.

## Usage

```bash
# Install a package
sigmaos-zypper install <package>

# Remove a package
sigmaos-zypper remove <package>

# Search for a package
sigmaos-zypper search <query>

# Update system
sigmaos-zypper update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also
- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
- [Registry entry](../Component-SigmaOS-zypper)
- [Full component guide](../SigmaOS-zypper)
- [SigmaOS Home](../Home)

