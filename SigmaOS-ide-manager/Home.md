# SigmaOS-ide-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component ide-manager — IDE and editor configuration

## Usage
```bash
sigmaos-ide-manager add-ide <id> <name> <path> [kind]
sigmaos-ide-manager remove-ide <id>
sigmaos-ide-manager list-ides
sigmaos-ide-manager set-default <id>
sigmaos-ide-manager add-template <id> <name> <language> <path>
sigmaos-ide-manager remove-template <id>
sigmaos-ide-manager set-association <extension> <ide-id>
sigmaos-ide-manager path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-ide-manager)
- [Full component guide](../SigmaOS-ide-manager)

