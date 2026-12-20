# SigmaOS-genfstab

Generate fstab entries for mounted filesystems.

## Description

SigmaOS component for automatically generating /etc/fstab entries for mounted filesystems during installation. Provides CLI commands to add entries, list entries, and render fstab content.

## Features

- fstab entry management with device, mount point, filesystem type
- Multiple filesystem types (Ext4, Btrfs, Xfs, Reiserfs, F2fs, Swap, Vfat, Ntfs)
- Dump and pass configuration
- Render fstab file content
- JSON persistence at `$XDG_STATE_HOME/sigmaos/genfstab.json` — entries persist across CLI invocations (auto-save on `add`); written atomically (temp file + rename) with owner-only `0600` permissions
- Strict filesystem-type validation: unknown values fail with an error listing supported types

## Usage

```bash
# Add entry
sigmaos-genfstab add /dev/sda1 / ext4 defaults 1 1

# Add swap
sigmaos-genfstab add /dev/sda2 none swap defaults 0 0

# List entries
sigmaos-genfstab list

# Render fstab
sigmaos-genfstab render
```

## Commands

- `add <device> <mount> <type> <options> <dump> <pass>` - Add a fstab entry
- `list` - List all entries
- `render` - Render fstab file content
- `save` - Save fstab config to state file
- `load` - Load fstab config from state file
- `path` - Show state file path

## Filesystem Types

- `ext4` - Standard Linux filesystem
- `btrfs` - Copy-on-write filesystem with snapshots
- `xfs` - High-performance filesystem
- `reiserfs` - Journaled filesystem
- `f2fs` - Flash-friendly filesystem
- `swap` - Swap partition
- `vfat` - FAT filesystem
- `ntfs` - NTFS filesystem

## See Also
- [Registry entry](Component-SigmaOS-genfstab)

- [SigmaOS-chroot](SigmaOS-chroot.md)
- [SigmaOS-installer-config](SigmaOS-installer-config.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
