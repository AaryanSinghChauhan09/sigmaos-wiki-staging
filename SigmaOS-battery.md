# SigmaOS-battery

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component battery — SigmaOS integration for SigmaOS battery monitor: package management, config deployment, and CLI helpers.

## Features
- Battery capacity percentage
- Charging status
- Energy level in Wh
- Power consumption in W
- JSON output for scripting
- Reads from /sys/class/power_supply

## Usage
```bash
sigmaos-battery          # Show battery status
sigmaos-battery --json   # Show battery status in JSON format
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-battery)
- [SigmaOS-thermal-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-thermal-manager)
- [SigmaOS-powertop](https://github.com/AaryanSinghChauhan09/SigmaOS-powertop)
- [SigmaOS-uptime](https://github.com/AaryanSinghChauhan09/SigmaOS-uptime)
