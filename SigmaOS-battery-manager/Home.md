# SigmaOS-battery-manager

- Full component guide: [SigmaOS-battery-manager](../SigmaOS-battery-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component battery-manager — Battery monitoring and power management

## Usage
```bash
sigmaos-battery-manager status
sigmaos-battery-manager batteries
sigmaos-battery-manager add <id>
sigmaos-battery-manager remove <id>
sigmaos-battery-manager charge <id> <pct> <status>
sigmaos-battery-manager power-source <ac|battery|ups|unknown>
sigmaos-battery-manager profile-ac <performance|balanced|powersaver>
sigmaos-battery-manager profile-battery <performance|balanced|powersaver>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
