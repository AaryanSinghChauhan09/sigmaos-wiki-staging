# SigmaOS Kernel

SigmaOS kernel design and architecture documentation repository.

## Purpose

This repository contains design documentation, architecture specifications, and
inspiration from other open source operating systems for the SigmaOS kernel.
It is not a bootable kernel itself — the SigmaOS ISO uses the standard
Arch Linux kernel.

## Features

- Architecture documentation
- Kernel component designs
- Inspiration from Arch Linux, Omarchy, and other distributions
- Component interconnection specifications

## Build & Test

```sh
cargo test --lib
```

## License

GPL-3.0-or-later

## See Also

Related SigmaOS **Kernel** repositories:

- [SigmaOS-scheduler](../SigmaOS-scheduler/README.md) — Process scheduler
- [SigmaOS-allocators](../SigmaOS-allocators/README.md) — Memory allocators
- [SigmaOS-interrupt](../SigmaOS-interrupt/README.md) — Interrupt handling
