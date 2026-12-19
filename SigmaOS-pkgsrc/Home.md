# SigmaOS-pkgsrc

- Full component guide: [SigmaOS-pkgsrc](../SigmaOS-pkgsrc)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS-compatible wrapper for the pkgsrc package manager. Delegates to the system's pkgsrc while tracking installations in the SigmaOS solver database.

## Usage

```bash
# Install a package
sigmaos-pkgsrc install <package>

# Remove a package
sigmaos-pkgsrc remove <package>

# Search for a package
sigmaos-pkgsrc search <query>

# Update system
sigmaos-pkgsrc update
```

## Component Metadata

- `kind`: package_manager
- `format`: source
- `tier`: 1
- `stability`: active

## See Also

- [SigmaOS-pkg-core](../SigmaOS-pkg-core/Home) — Core package management logic
- [SigmaOS-system-profile](../SigmaOS-system-profile/Home) — Declarative system configuration
