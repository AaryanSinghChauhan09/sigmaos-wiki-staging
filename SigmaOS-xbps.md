# SigmaOS-xbps

SigmaOS component: **SigmaOS-xbps**.

## Description

SigmaOS-compatible wrapper for the Void xbps-install package manager. Delegates to the system's xbps-install while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-xbps info <package>

# List installed packages
sigmaos-xbps list [query]

# Check system consistency
sigmaos-xbps check [package]

# List package files
sigmaos-xbps files <package>

# Clean package cache
sigmaos-xbps clean

# Remove unused dependencies
sigmaos-xbps autoremove
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `xbps-query -Rs`
- **Info**: Package metadata with `xbps-query -R`
- **List**: Installed package listing with `xbps-query -l`
- **Check**: System consistency check with `xbps-checkvers`
- **Files**: Package file listing with `xbps-query -Rf`
- **Clean**: Package cache cleanup with `xbps-remove -O`
- **Autoremove**: Unused dependency removal with `xbps-remove -o`

## See Also
- [Registry entry](Component-SigmaOS-xbps)

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
