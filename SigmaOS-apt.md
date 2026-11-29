# SigmaOS-apt

SigmaOS component: **SigmaOS-apt**.

## Description

SigmaOS-compatible wrapper for the Debian/Ubuntu apt-get package manager. Delegates to the system's apt-get while tracking installations in the SigmaOS solver database.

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

# Show package info
sigmaos-apt info <package>

# List installed packages
sigmaos-apt list [query]

# Check system consistency
sigmaos-apt check [package]

# List package files
sigmaos-apt files <package>

# Clean package cache
sigmaos-apt clean

# Upgrade system
sigmaos-apt upgrade

# Remove unused dependencies
sigmaos-apt autoremove
```

## Features

- **Install/Remove**: Package installation and removal with solver DB tracking
- **Search**: Package search with `apt-cache search`
- **Info**: Package metadata with `apt-cache show`/`policy`
- **List**: Installed package listing with `dpkg -l`
- **Check**: System consistency check with `dpkg --audit`/`-V`
- **Files**: Package file listing with `dpkg -L`
- **Clean**: Package cache cleanup with `apt-get clean`
- **Upgrade**: System upgrade with `apt-get upgrade`
- **Autoremove**: Unused dependency removal with `apt-get autoremove`

## See Also

- [Home](Home.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver.md)
