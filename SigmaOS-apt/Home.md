# SigmaOS-apt

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the Debian/Ubuntu apt package manager. Delegates to the system's apt-get while tracking installations in the SigmaOS solver database.

## Usage

```bash
# Install a package
sigmaos-apt install <package>

# Remove a package
sigmaos-apt remove <package>

# Search for a package
sigmaos-apt search <query>

# Update system
sigmaos-apt update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also

- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
