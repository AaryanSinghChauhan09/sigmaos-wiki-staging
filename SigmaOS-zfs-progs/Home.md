# SigmaOS-zfs-progs

> Low-level ZFS command wrapper

## Status

- **Component**: sigmaos-zfs-progs
- **State**: Implemented — Rust CLI passthrough wrapper
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-zfs-progs

## Overview

Low-level ZFS wrapper for SigmaOS. Passes allowlisted `zfs`/`zpool`
subcommands through to the system tools with dataset/pool name
validation, plus convenience commands for pool status, scrubbing,
dataset listing, and snapshot listing.

## Commands

```sh
sigmaos-zfs-progs zfs <cmd> [args...]     Allowlisted `zfs` subcommand
sigmaos-zfs-progs zpool <cmd> [args...]   Allowlisted `zpool` subcommand
sigmaos-zfs-progs status                  zpool status
sigmaos-zfs-progs scrub <pool>            Start a pool scrub
sigmaos-zfs-progs datasets                List datasets
sigmaos-zfs-progs snapshots <dataset>     List snapshots
```

## See Also
- [SigmaOS-zfs](../SigmaOS-zfs) — high-level dataset/snapshot manager
- [SigmaOS-zfs-snapshots](../SigmaOS-zfs-snapshots/Home) — snapshot scheduling
- [SigmaOS-btrfs-subvols](../SigmaOS-btrfs-subvols/Home) — Btrfs alternative
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [Registry entry](../Component-SigmaOS-zfs-progs)
- [Full component guide](../SigmaOS-zfs-progs)
- [SigmaOS Home](../Home)

