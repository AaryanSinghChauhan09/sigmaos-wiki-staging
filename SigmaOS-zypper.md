# SigmaOS-zypper

SigmaOS component: **SigmaOS-zypper**.

## Description

SigmaOS-compatible wrapper for the openSUSE zypper package manager. Delegates to the system's zypper while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-zypper info <package>

# List installed packages
sigmaos-zypper list [query]

# Check system consistency
sigmaos-zypper check [package]

# List package files
sigmaos-zypper files <package>

# Clean package cache
sigmaos-zypper clean

# Upgrade system
sigmaos-zypper upgrade

# Apply security patches
sigmaos-zypper patch
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `zypper search`
- **Info**: Package metadata with `zypper info`
- **List**: Installed package listing with `zypper search -is`
- **Check**: System consistency check with `zypper verify`/`rpm -V`
- **Files**: Package file listing with `rpm -ql`
- **Clean**: Package cache cleanup with `zypper clean`
- **Upgrade**: System upgrade with `zypper update`
- **Patch**: Security patch application with `zypper patch`

## See Also

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
