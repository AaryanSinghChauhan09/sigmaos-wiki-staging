# SigmaOS-storage-manager

- Full component guide: [SigmaOS-storage-manager](../SigmaOS-storage-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component storage-manager — Storage device and filesystem management

## Usage
```bash
sigmaos-storage-manager devices
sigmaos-storage-manager add-device <path> <type> <size_bytes>
sigmaos-storage-manager remove-device <path>
sigmaos-storage-manager smart <path> <ok|failing|unknown>
sigmaos-storage-manager partitions [parent]
sigmaos-storage-manager add-partition <path> <parent> <num> <size>
sigmaos-storage-manager mounts
sigmaos-storage-manager add-mount <mp> <dev> <fs> <size> <used>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
