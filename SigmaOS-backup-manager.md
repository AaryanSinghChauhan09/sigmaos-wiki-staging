# SigmaOS-backup-manager

Backup and snapshot management for SigmaOS.

## Features

- **Backup Jobs**: Create scheduled backup jobs
- **Schedule Types**: Hourly, daily, weekly, monthly, cron expression
- **Retention Policies**: Keep N backups, keep for N days
- **Backends**: Local filesystem, remote storage (S3, SFTP)
- **Backup Sources**: Directories, entire filesystem
- **Compression**: Enable/disable compression
- **Encryption**: Encrypt backups with password/key
- **Statistics**: Backup size, duration, success/failure rate
- **History**: Backup log with success/failure status
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/backup-manager.json`

## CLI

```
sigmaos-backup-manager add-job <id> <source> <backend> <schedule>
sigmaos-backup-manager remove-job <id>
sigmaos-backup-manager list-jobs
sigmaos-backup-manager get-job <id>
sigmaos-backup-manager run-job <id>
sigmaos-backup-manager set-retention <id> <keep> <days>
sigmaos-backup-manager compression <id> [true|false]
sigmaos-backup-manager encryption <id> [true|false]
sigmaos-backup-manager history [id]
sigmaos-backup-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-backup-manager)

- [SigmaOS-snapshot](https://github.com/AaryanSinghChauhan09/SigmaOS-snapshot)
- [SigmaOS-btrfs](https://github.com/AaryanSinghChauhan09/SigmaOS-btrfs)
- [SigmaOS-zfs](https://github.com/AaryanSinghChauhan09/SigmaOS-zfs)
