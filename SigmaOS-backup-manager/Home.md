# SigmaOS-backup-manager

- Full component guide: [SigmaOS-backup-manager](../SigmaOS-backup-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component backup-manager — Backup job and restore point management

## Usage
```bash
sigmaos-backup-manager jobs
sigmaos-backup-manager add <name> <dest> <src...>
sigmaos-backup-manager remove <name>
sigmaos-backup-manager set-type <name> <full|incremental|differential>
sigmaos-backup-manager set-schedule <name> <manual|daily:H|weekly:D|interval:H>
sigmaos-backup-manager set-retention <name> <n>
sigmaos-backup-manager run <name>
sigmaos-backup-manager complete <snap> <size> <files> <verified>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
