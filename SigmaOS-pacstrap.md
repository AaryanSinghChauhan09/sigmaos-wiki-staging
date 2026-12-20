# SigmaOS-pacstrap

Install packages to new system during installation.

## Description

SigmaOS component for installing packages to a new Arch Linux system during installation. Provides CLI commands to manage target directory and package list.

## Features

- Target directory management
- Package list management
- Versioned JSON state at `$XDG_STATE_HOME/sigmaos/pacstrap.json` — persists both target and packages; legacy bare-array state files still load (target defaults to `/mnt`). Written atomically (temp file + rename) with owner-only `0600` permissions

## Usage

```bash
# Create pacstrap target
sigmaos-pacstrap create /mnt

# Add package
sigmaos-pacstrap add base

# List packages
sigmaos-pacstrap list
```

## Commands

- `create <target>` - Create a pacstrap target directory (persists target immediately)
- `add <package>` - Add a package to install
- `list` - List configured packages
- `path` - Show state file path

## See Also
- [Registry entry](Component-SigmaOS-pacstrap)

- [SigmaOS-chroot](SigmaOS-chroot.md)
- [SigmaOS-installer-config](SigmaOS-installer-config.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
