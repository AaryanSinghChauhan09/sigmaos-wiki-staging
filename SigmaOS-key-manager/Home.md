# SigmaOS-key-manager

- Full component guide: [SigmaOS-key-manager](../SigmaOS-key-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component key-manager — Encryption key lifecycle management

## Usage
```bash
sigmaos-key-manager keys
sigmaos-key-manager usable
sigmaos-key-manager add <id> <name> <type> <algo> <bits> <material-path>
sigmaos-key-manager remove <id>
sigmaos-key-manager get <id>
sigmaos-key-manager revoke <id>
sigmaos-key-manager rotate <id>
sigmaos-key-manager expire <id> <days>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
