# SigmaOS Interrupt

Interrupt handling and IRQ management for SigmaOS.

## Overview

SigmaOS-interrupt provides the IRQ abstraction layer: interrupt controller interaction, IRQ registration/dispatch, and handler management for device drivers and kernel subsystems.

## Features

- **IRQ management**: register, enable, disable, and route interrupts
- **Dispatch layer**: routes controller interrupts to registered handlers
- **Driver interface**: the contract kernel drivers use to receive device interrupts

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Kernel](../SigmaOS-kernel/Home.md)
- [Registry entry](../Component-SigmaOS-interrupt)
- [Full component guide](../SigmaOS-interrupt)
- [SigmaOS Home](../Home)

