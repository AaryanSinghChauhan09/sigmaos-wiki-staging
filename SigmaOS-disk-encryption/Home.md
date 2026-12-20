# SigmaOS-disk-encryption

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component disk-encryption — Disk encryption management

## Usage
```bash
sigmaos-disk-encryption add-volume <id> <device> <mapper> <cipher> <key-size>
sigmaos-disk-encryption remove-volume <id>
sigmaos-disk-encryption list-volumes
sigmaos-disk-encryption add-keyfile <id> <path> <volume>
sigmaos-disk-encryption list-keyfiles
sigmaos-disk-encryption path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-disk-encryption)
- [Full component guide](../SigmaOS-disk-encryption)

