# SigmaOS-timeshift

System snapshot and restore tool for SigmaOS, inspired by Arch Linux
`timeshift` and Omarchy snapshot workflows.

## Overview

`sigmaos-timeshift` creates point-in-time backups of critical system
directories and restores them on demand — the safety net for
touching `/etc`, boot config, and package state.

## Usage

```bash
sigmaos-timeshift <command>
```

## Commands

| Command | Description |
|---------|-------------|
| `create [desc]` | Snapshot system directories |
| `list` | List snapshots with date/size |
| `restore <name>` | Restore a snapshot (prompts first) |
| `delete <name>` | Delete a snapshot |
| `info <name>` | Show snapshot details + metadata |
| `config` | View/edit `~/.config/sigmaos/timeshift.conf` |

## What gets backed up

- `/etc`
- `/boot`
- `/var/lib/pacman/local` (package database — needed to reinstall the
  exact package set after restore)
- `$HOME` when `include_home` is `true` in the config

Backups use `rsync -a` (with configured `exclude_patterns`) and fall
back to `cp -a`. A `manifest.json` records each source→snapshot-dir
mapping so `restore` replays exactly what was captured, with
`rsync --delete` semantics.

## Configuration

`~/.config/sigmaos/timeshift.conf` (JSON):

```json
{
  "snapshot_dir": "/var/lib/sigmaos/snapshots",
  "schedule": "daily",
  "keep": 7,
  "compression": "zstd",
  "include_home": false,
  "exclude_patterns": ["/tmp/*", "/var/cache/*", "/var/log/*"]
}
```

Environment overrides: `SIGMAOS_SNAPSHOT_DIR`,
`SIGMAOS_TIMESHIFT_CONFIG`.

Requires `sudo` for system paths, `rsync` preferred, `jq` for config
and manifest parsing.

## See Also
- [Registry entry](Component-SigmaOS-timeshift)

- [SigmaOS-snapshot](https://github.com/AaryanSinghChauhan09/SigmaOS-init-openrc)
- [SigmaOS-ab-boot](https://github.com/AaryanSinghChauhan09/SigmaOS-ab-boot)
- [SigmaOS-generations](https://github.com/AaryanSinghChauhan09/SigmaOS-generations)
