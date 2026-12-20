# SigmaOS-udevd

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component udevd — Device event daemon and rule engine

## Usage
```bash
sigmaos-udevd devices [subsystem]
sigmaos-udevd get <devpath>
sigmaos-udevd add-device <devpath> <subsystem> [devname] [driver]
sigmaos-udevd remove-device <devpath>
sigmaos-udevd event <devpath> <action>
sigmaos-udevd rules
sigmaos-udevd add-rule <id> <name> [subsystem] [key=val]
sigmaos-udevd remove-rule <id>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-udevd)
- [Full component guide](../SigmaOS-udevd)

