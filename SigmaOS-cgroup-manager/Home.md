# SigmaOS-cgroup-manager

- Full component guide: [SigmaOS-cgroup-manager](../SigmaOS-cgroup-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component cgroup-manager — cgroup v2 resource control management

## Usage
```bash
sigmaos-cgroup-manager list
sigmaos-cgroup-manager create <path>
sigmaos-cgroup-manager remove <path>
sigmaos-cgroup-manager get <path>
sigmaos-cgroup-manager set <path> <key> <val>
sigmaos-cgroup-manager add-pid <path> <pid>
sigmaos-cgroup-manager remove-pid <path> <pid>
sigmaos-cgroup-manager children <path>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
