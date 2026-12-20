# SigmaOS-chroot

Arch Linux chroot management for installation and maintenance.

## Description

SigmaOS component for managing Arch Linux chroot environments during installation and maintenance. Provides CLI commands to create chroots, manage mounts, and execute commands inside chroots.

## Features

- Chroot creation and management
- Mount management (proc, sys, dev, devpts, run, bind)
- Mount/unmount all filesystems
- Execute commands inside chroot
- Versioned JSON state at `$XDG_STATE_HOME/sigmaos/arch-chroot.json` — persists both chroot path and mounts; legacy bare-array state files still load (path defaults to `/mnt`). Written atomically (temp file + rename) with owner-only `0600` permissions
- Mount/unmount failures (spawn errors, non-zero exits) propagate as errors; a failed `mount-all` rolls back already-mounted filesystems
- `execute <program> [args...]` passes argv verbatim — arguments containing spaces are preserved

## Usage

```bash
# Create chroot (persists path)
sigmaos-chroot create /mnt

# Add mount
sigmaos-chroot add-mount /proc proc proc

# List mounts
sigmaos-chroot list-mounts

# Mount all
sigmaos-chroot mount-all

# Execute command
sigmaos-chroot execute pacman -Syu

# Unmount all
sigmaos-chroot unmount-all
```

## Commands

- `create <path>` - Create a chroot environment
- `add-mount <source> <target> <type>` - Add a mount point
- `list-mounts` - List configured mounts
- `mount-all` - Mount all configured filesystems
- `unmount-all` - Unmount all filesystems
- `execute <command>` - Execute command inside chroot
- `path` - Show state file path

## Mount Types

- `proc` - /proc filesystem
- `sys` - /sys filesystem
- `dev` - /dev device directory
- `devpts` - /dev/pts pseudo-terminal filesystem
- `run` - /run directory
- `bind` - Bind mount

## See Also
- [Registry entry](Component-SigmaOS-chroot)

- [SigmaOS-installer-config](SigmaOS-installer-config.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-genfstab](SigmaOS-genfstab.md)
