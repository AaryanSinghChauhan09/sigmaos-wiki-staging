# SigmaOS-fstrim

TRIM and discard management for SSDs and thin provisioned storage.

## Features

- **TRIM Scheduling**: Schedule periodic TRIM operations
- **Schedule Types**: Hourly, daily, weekly, monthly, cron
- **Device Selection**: TRIM specific devices or all
- **Discard Options**: Continuous discard vs periodic TRIM
- **TRIM Verification**: Verify TRIM success
- **Statistics**: Bytes trimmed, duration, last run
- **History**: TRIM operation history
- **Error Handling**: Retry on failure, error logging
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/fstrim.json`

## CLI

```
sigmaos-fstrim trim [device]
sigmaos-fstrim schedule <type> [expression]
sigmaos-fstrim list-devices
sigmaos-fstrim set-discard <device> [continuous|periodic]
sigmaos-fstrim history
sigmaos-fstrim status
sigmaos-fstrim path
```

## See Also
- [Registry entry](Component-SigmaOS-fstrim)

- [SigmaOS-btrfs](https://github.com/AaryanSinghChauhan09/SigmaOS-btrfs)
- [SigmaOS-zfs](https://github.com/AaryanSinghChauhan09/SigmaOS-zfs)
- [SigmaOS-lvm](https://github.com/AaryanSinghChauhan09/SigmaOS-lvm)
