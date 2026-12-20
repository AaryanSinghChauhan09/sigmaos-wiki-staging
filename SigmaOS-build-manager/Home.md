# SigmaOS-build-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component build-manager — Build system management

## Usage
```bash
sigmaos-build-manager add-profile <id> <name> <build-type> <opt> <jobs>
sigmaos-build-manager remove-profile <id>
sigmaos-build-manager list-profiles
sigmaos-build-manager set-default <id>
sigmaos-build-manager record-build <project> <system> <profile> [success]
sigmaos-build-manager history
sigmaos-build-manager path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-build-manager)
- [Full component guide](../SigmaOS-build-manager)

