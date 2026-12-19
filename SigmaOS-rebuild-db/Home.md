# SigmaOS-rebuild-db

- Full component guide: [SigmaOS-rebuild-db](../SigmaOS-rebuild-db)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component rebuild-db — SigmaOS rebuild-db component - SigmaOS rebuild database tool for dependency tracking

## Usage
```bash
sigmaos-rebuild-db add <from> <to>
sigmaos-rebuild-db remove <from> <to>
sigmaos-rebuild-db dependents <package>
sigmaos-rebuild-db dependencies <package>
sigmaos-rebuild-db chain <package>
sigmaos-rebuild-db cycles
sigmaos-rebuild-db stats
sigmaos-rebuild-db save
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
