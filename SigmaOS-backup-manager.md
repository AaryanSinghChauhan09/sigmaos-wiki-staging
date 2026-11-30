# SigmaOS-backup-manager

Backup job and restore point management for SigmaOS.

## Features

## Features
- Jobs with sources, destination, type, schedule
- Types: full/incremental/differential
- Schedules: manual/daily/weekly/interval
- Snapshot records with verification
- Retention policy enforcement
- JSON persistence: `$XDG_STATE_HOME/sigmaos/backup-manager.json`

## CLI
`jobs` `add` `remove` `set-type` `set-schedule` `set-retention` `run` `complete` `snapshots` `delete-snapshot` `enforce-retention` `stats` `path`

## See Also

- [SigmaOS Home](./Home)
