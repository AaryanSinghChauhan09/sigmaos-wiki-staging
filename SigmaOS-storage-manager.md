# SigmaOS-storage-manager

Storage volume and pool management for SigmaOS.

## Features

- **Storage Pools**: Create/manage storage pools (btrfs, zfs, lvm)
- **Volumes**: Create/delete/resize volumes within pools
- **Quotas**: Set per-volume quotas
- **Compression**: Enable/disable pool compression
- **Deduplication**: Enable/disable deduplication
- **Snapshots**: Per-volume snapshot management
- **Monitoring**: Pool/volume usage, free space
- **Alerting**: Threshold-based usage alerts
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/storage-manager.json`

## CLI

```
sigmaos-storage-manager add-pool <id> <type> <devices>
sigmaos-storage-manager remove-pool <id>
sigmaos-storage-manager list-pools
sigmaos-storage-manager add-volume <pool> <name> <size>
sigmaos-storage-manager remove-volume <pool> <name>
sigmaos-storage-manager resize-volume <pool> <name> <size>
sigmaos-storage-manager quota <pool> <name> <size>
sigmaos-storage-manager compression <pool> [true|false]
sigmaos-storage-manager dedup <pool> [true|false]
sigmaos-storage-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-storage-manager)

- [SigmaOS-btrfs](https://github.com/AaryanSinghChauhan09/SigmaOS-btrfs)
- [SigmaOS-zfs](https://github.com/AaryanSinghChauhan09/SigmaOS-zfs)
- [SigmaOS-lvm](https://github.com/AaryanSinghChauhan09/SigmaOS-lvm)
