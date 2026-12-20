# SigmaOS-snapshot

Btrfs system snapshot and rollback controller for SigmaOS — create,
list, restore, delete, diff, and clean snapshots with pacman hook
integration and subvolume rollbacks.

## Overview

`sigmaos-snapshot` manages Btrfs snapshots of the root subvolume,
giving SigmaOS instant system rollback and recovery points. It
integrates with pacman hooks so snapshots can be taken automatically
before and after package transactions.

## Usage

```bash
sigmaos-snapshot <action> [options]
```

## Actions

| Action | Description |
|--------|-------------|
| `create [desc] [--read-write]` | Create a new snapshot |
| `list [--json]` | List snapshots |
| `rollback <name-or-id>` | Roll back to a snapshot |
| `delete <name-or-id>` | Delete a snapshot |
| `diff <name-or-id>` | Show differences vs a snapshot |
| `clean [--keep <count>]` | Remove old snapshots, keep N |
| `hook <pre|post> [desc]` | Pacman hook entry point |
| `status` | Show snapshot/subvolume status (default) |

## Requirements

- Btrfs root filesystem (the tool reports a notice on non-Btrfs roots)
- `btrfs-progs`; `rsync` recommended for file-level operations

## See Also
- [Registry entry](Component-SigmaOS-snapshot)

- [SigmaOS-btrfs-subvols](SigmaOS-btrfs-subvols)
- [SigmaOS-timeshift](SigmaOS-timeshift)
- [SigmaOS-ab-boot](SigmaOS-ab-boot)
- [SigmaOS-generations](SigmaOS-generations)
- [[SigmaOS-snapshot-scheduler]]
