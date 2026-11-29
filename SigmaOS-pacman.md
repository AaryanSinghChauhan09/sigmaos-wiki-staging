# SigmaOS-pacman

SigmaOS component: **SigmaOS-pacman**.

## Description

SigmaOS-compatible wrapper for the Arch Linux pacman package manager. Delegates to the system's pacman while tracking installations in the SigmaOS solver database. Generates `/etc/pacman.d/sigmaos.conf` with core/extra mirrors when needed.

## Usage

```bash
# Install a package
sigmaos-pacman install <package>

# Remove a package
sigmaos-pacman remove <package>

# Search for a package
sigmaos-pacman search <query>

# Update system
sigmaos-pacman update

# Show package info
sigmaos-pacman info <package>

# List installed packages
sigmaos-pacman list [query]

# Check system consistency
sigmaos-pacman check [package]

# List package files
sigmaos-pacman files <package>

# List foreign (AUR) packages
sigmaos-pacman foreign

# List native (repository) packages
sigmaos-pacman native

# Clean package cache
sigmaos-pacman clean

# Sync package databases
sigmaos-pacman sync
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `pacman -Ss`
- **Info**: Package metadata with `pacman -Qi`/`-Si`
- **List**: Installed package listing with `pacman -Q`/`-Qs`
- **Check**: System consistency check with `pacman -Qk`
- **Files**: Package file listing with `pacman -Ql`
- **Foreign/Native**: AUR vs repository package distinction
- **Clean**: Package cache cleanup with `paccache`/`pacman -Sc`
- **Sync**: Package database synchronization

## Integration

This component is invoked by the SigmaOS package manager dispatcher (`sigmaos-pm`) when the package manager format is set to `arch-pkg` in `system.toml`.

## See Also

- [Home](Home.md)
- [SigmaOS-ISO](SigmaOS-ISO.md)
- [SigmaOS-system-profile](SigmaOS-system-profile.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
