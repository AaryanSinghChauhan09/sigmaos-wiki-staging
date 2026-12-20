# SigmaOS-state-archive

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component state-archive — SigmaOS system state backup/restore — timestamped compressed archives with rotation.

## Features
- Creates compressed tar archives of system state (configs, package lists, unit files)
- Timestamped archives with rotation by count
- Optional borg or restic backend for deduplicated, encrypted backups
- Restore functionality with safety confirmation
- Configurable paths and retention policy

## Usage
```bash
# tar backend (default)
sigmaos-state-archive create [name]
sigmaos-state-archive list
sigmaos-state-archive restore <name>
sigmaos-state-archive prune [N]

# borg backend
SIGMAOS_STATE_BACKEND=borg sigmaos-state-archive init-borg
SIGMAOS_STATE_BACKEND=borg sigmaos-state-archive create [name]

# restic backend
SIGMAOS_STATE_BACKEND=restic sigmaos-state-archive init-restic
SIGMAOS_STATE_BACKEND=restic sigmaos-state-archive create [name]
```

## Build & Test
```sh
bash -n sigmaos-state-archive
./sigmaos-state-archive --help
```

## See Also
- [Registry entry](Component-SigmaOS-state-archive)
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO)
- [SigmaOS-snapshot](https://github.com/AaryanSinghChauhan09/SigmaOS-snapshot)
- [SigmaOS-timeshift](https://github.com/AaryanSinghChauhan09/SigmaOS-timeshift)
