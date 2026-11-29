# SigmaOS-dnf

SigmaOS component: **SigmaOS-dnf**.

## Description

SigmaOS-compatible wrapper for the Fedora dnf package manager. Delegates to the system's dnf while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-dnf info <package>

# List installed packages
sigmaos-dnf list [query]

# Check system consistency
sigmaos-dnf check [package]

# List package files
sigmaos-dnf files <package>

# Clean package cache
sigmaos-dnf clean

# Upgrade system
sigmaos-dnf upgrade

# Remove unused dependencies
sigmaos-dnf autoremove

# Show transaction history
sigmaos-dnf history
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `dnf search`
- **Info**: Package metadata with `dnf info`
- **List**: Installed package listing with `dnf list`
- **Check**: System consistency check with `dnf check`/`rpm -V`
- **Files**: Package file listing with `dnf repoquery -l`
- **Clean**: Package cache cleanup with `dnf clean all`
- **Upgrade**: System upgrade with `dnf upgrade`
- **Autoremove**: Unused dependency removal with `dnf autoremove`
- **History**: Transaction history with `dnf history`

## See Also

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
