# SigmaOS-xbps

- Full component guide: [SigmaOS-xbps](../SigmaOS-xbps)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

Void Linux xbps wrapper for SigmaOS. Delegates to the system's xbps‑install / xbps‑remove while tracking installs in the SigmaOS solver DB. Supports install, remove, and search actions.

## Usage

```bash
# Install a package
sigmaos-xbps install <package>

# Remove a package
sigmaos-xbps remove <package>

# Search for a package
sigmaos-xbps search <query>

# Update system
sigmaos-xbps update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also

- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
