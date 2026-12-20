# SigmaOS-pkgsrc

SigmaOS component: **SigmaOS-pkgsrc**.

## Description

SigmaOS-compatible wrapper for the pkgsrc pkgin package manager. Delegates to the system's pkgin while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-pkgsrc info <package>

# List installed packages
sigmaos-pkgsrc list [query]

# Check system consistency
sigmaos-pkgsrc check [package]

# List package files
sigmaos-pkgsrc files <package>

# Clean package cache
sigmaos-pkgsrc clean

# Remove unused dependencies
sigmaos-pkgsrc autoremove
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `pkgin search`
- **Info**: Package metadata with `pkgin info`
- **List**: Installed package listing with `pkgin list`
- **Check**: System consistency check with `pkg_check`/`pkg_admin check`
- **Files**: Package file listing with `pkg_admin pm-objdump -F`
- **Clean**: Package cache cleanup with `pkgin autoremove`
- **Autoremove**: Unused dependency removal with `pkgin autoremove`

## See Also
- [Registry entry](Component-SigmaOS-pkgsrc)

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
