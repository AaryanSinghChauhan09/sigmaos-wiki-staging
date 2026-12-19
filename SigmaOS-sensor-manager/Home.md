# SigmaOS-sensor-manager

- Full component guide: [SigmaOS-sensor-manager](../SigmaOS-sensor-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component sensor-manager — Hardware sensor monitoring

## Usage
```bash
sigmaos-sensor-manager sensors
sigmaos-sensor-manager add <id> <label> <type>
sigmaos-sensor-manager remove <id>
sigmaos-sensor-manager update <id> <value>
sigmaos-sensor-manager threshold <id> <min|max|critmin|critmax> <value>
sigmaos-sensor-manager alerts
sigmaos-sensor-manager history <id>
sigmaos-sensor-manager by-type <type>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
