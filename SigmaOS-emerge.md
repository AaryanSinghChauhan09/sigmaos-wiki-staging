# SigmaOS-emerge

SigmaOS component: **SigmaOS-emerge**.

## Description

SigmaOS-compatible wrapper for the Gentoo emerge package manager. Delegates to the system's emerge while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-emerge info <package>

# List installed packages
sigmaos-emerge list [query]

# Check system consistency
sigmaos-emerge check [package]

# List package files
sigmaos-emerge files <package>

# Clean package cache
sigmaos-emerge clean

# Remove unused dependencies
sigmaos-emerge depclean

# Sync portage tree
sigmaos-emerge sync
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `emerge --search`
- **Info**: Package metadata with `emerge --info`
- **List**: Installed package listing with `qlist -I`
- **Check**: System consistency check with `emerge --check`/`qcheck`
- **Files**: Package file listing with `qlist -L`
- **Clean**: Package cache cleanup with `emerge --depclean`
- **Depclean**: Unused dependency removal with `emerge --depclean`
- **Sync**: Portage tree synchronization with `emerge --sync`

## See Also

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
