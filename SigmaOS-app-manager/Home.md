# SigmaOS-app-manager

- Full component guide: [SigmaOS-app-manager](../SigmaOS-app-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component app-manager — Application and desktop entry management

## Usage
```bash
sigmaos-app-manager register <id> <name> <exec>
sigmaos-app-manager remove <id>
sigmaos-app-manager list
sigmaos-app-manager get <id>
sigmaos-app-manager category <cat>
sigmaos-app-manager pinned
sigmaos-app-manager visible
sigmaos-app-manager launch <id>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
