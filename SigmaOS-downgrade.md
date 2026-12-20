# SigmaOS-downgrade

Package downgrade tool for SigmaOS, inspired by Arch Linux `downgrade`.

## Overview

`sigmaos-downgrade` allows downgrading packages to previous versions using local package cache or system snapshots.

## Features

- **Version listing**: Show available versions for downgrade
- **Cache-based**: Use locally cached package versions
- **Snapshot restore**: Restore packages from system snapshots
- **Multi-PM support**: Works with pacman, apt, dnf, zypper
- **Interactive selection**: Choose version interactively or specify directly

## Usage

```bash
# List available versions
sigmaos-downgrade --list firefox

# Interactive downgrade
sigmaos-downgrade firefox

# Downgrade to specific snapshot
sigmaos-downgrade --snapshot snap-20240101 firefox

# Dry run
sigmaos-downgrade --dry-run firefox
```

## Options

| Option | Description |
|--------|-------------|
| `-l, --list` | List available versions for downgrade |
| `-y, --yes` | Assume yes for all prompts |
| `-d, --dry-run` | Show what would be done |
| `--snapshot <id>` | Downgrade to specific snapshot |
| `--cache` | Use package cache only |
| `--repo <name>` | Specify repository |

## See Also
- [Registry entry](Component-SigmaOS-downgrade)
- [SigmaOS-update-system](SigmaOS-update-system)
- [SigmaOS-generations](SigmaOS-generations)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-btrfs-subvols](SigmaOS-btrfs-subvols)
- [SigmaOS-zfs-snapshots](SigmaOS-zfs-snapshots)
