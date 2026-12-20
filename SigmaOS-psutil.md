# SigmaOS-psutil

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component psutil — SigmaOS system resource monitoring tool with CPU, memory, and disk information

## Features
- CPU usage and core count
- Memory usage statistics
- Disk usage information
- JSON output for scripting
- Reads from /proc filesystem

## Usage
```bash
sigmaos-psutil          # Show system info summary
sigmaos-psutil --json   # Show system info in JSON format
sigmaos-psutil --cpu    # Show CPU info
sigmaos-psutil --mem    # Show memory info
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-psutil)
- [SigmaOS-uptime](https://github.com/AaryanSinghChauhan09/SigmaOS-uptime)
- [SigmaOS-thermal-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-thermal-manager)
- [SigmaOS-process-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-process-manager)
