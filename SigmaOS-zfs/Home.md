# SigmaOS-zfs

> ZFS dataset and snapshot manager

## Status

- **Component**: sigmaos-zfs
- **State**: Implemented — Rust CLI wrapping `zfs`/`zpool`
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-zfs

## Overview

SigmaOS-native ZFS dataset and snapshot manager. Provides commands for
listing, creating, and destroying datasets; creating and listing
snapshots (`sigmaos-YYYYMMDD-HHMMSS` names); rollback; snapshot
deletion; and pool status.

Dataset names are validated before dispatch; requires `zfs-utils` on
the system.

## Commands

```sh
sigmaos-zfs list                     List datasets
sigmaos-zfs create <dataset>         Create a dataset
sigmaos-zfs destroy <dataset> [-r]   Destroy a dataset
sigmaos-zfs snap <dataset> [name]    Create a snapshot
sigmaos-zfs snaps <dataset>          List snapshots
sigmaos-zfs rollback <ds@snap>       Roll back to a snapshot
sigmaos-zfs destroy-snap <ds@snap>   Destroy a snapshot
sigmaos-zfs pools                    List pools
sigmaos-zfs status                   Pool status
```

## See Also
- [SigmaOS-zfs-progs](../SigmaOS-zfs-progs/Home) — low-level zfs/zpool wrapper
- [SigmaOS-zfs-snapshots](../SigmaOS-zfs-snapshots/Home) — snapshot scheduling
- [SigmaOS-btrfs-subvols](../SigmaOS-btrfs-subvols/Home) — Btrfs alternative
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [Registry entry](../Component-SigmaOS-zfs)
- [Full component guide](../SigmaOS-zfs)
- [SigmaOS Home](../Home)

