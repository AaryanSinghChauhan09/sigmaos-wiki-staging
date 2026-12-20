# SigmaOS-uptime

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component uptime — SigmaOS system uptime monitoring tool with human-readable and JSON output

## Features
- Human-readable uptime format
- JSON output for scripting
- Seconds-only output
- Boot time tracking
- Reads from /proc/uptime

## Usage
```bash
sigmaos-uptime          # Show uptime in human-readable format
sigmaos-uptime --json   # Show uptime in JSON format
sigmaos-uptime --seconds # Show uptime in seconds
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-uptime)
- [SigmaOS-thermal-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-thermal-manager)
- [SigmaOS-process-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-process-manager)
- [SigmaOS-audit-log](https://github.com/AaryanSinghChauhan09/SigmaOS-audit-log)
