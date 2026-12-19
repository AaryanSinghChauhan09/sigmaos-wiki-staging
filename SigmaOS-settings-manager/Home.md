# SigmaOS-settings-manager

- Full component guide: [SigmaOS-settings-manager](../SigmaOS-settings-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component settings-manager — System-wide settings management

## Usage
```bash
sigmaos-settings-manager register <key> <group> <type> <value>
sigmaos-settings-manager remove <key>
sigmaos-settings-manager list
sigmaos-settings-manager get <key>
sigmaos-settings-manager set <key> <value>
sigmaos-settings-manager reset <key>
sigmaos-settings-manager group <group>
sigmaos-settings-manager groups
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
