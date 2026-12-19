# SigmaOS-fstrim

- Full component guide: [SigmaOS-fstrim](../SigmaOS-fstrim)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component fstrim — TRIM/discard management for SSDs

## Usage
```bash
sigmaos-fstrim targets
sigmaos-fstrim due
sigmaos-fstrim add <mp> <dev> <fs>
sigmaos-fstrim remove <mp>
sigmaos-fstrim support <mp> <status>
sigmaos-fstrim enable <mp> | disable <mp>
sigmaos-fstrim interval <mp> <hours>
sigmaos-fstrim trim <mp> <bytes> <ms> <success>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
