# SigmaOS-input-manager

- Full component guide: [SigmaOS-input-manager](../SigmaOS-input-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component input-manager — Input device manager for keyboard, mouse, touchpad

## Usage
```bash
# Add a keyboard
sigmaos-input-manager add "Built-in Keyboard" keyboard
# Add a mouse
sigmaos-input-manager add "USB Mouse" mouse
# List all devices
sigmaos-input-manager list
# Set default keyboard
sigmaos-input-manager set-default-keyboard <device-id>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
