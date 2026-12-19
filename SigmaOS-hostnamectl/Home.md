# SigmaOS-hostnamectl

- Full component guide: [SigmaOS-hostnamectl](../SigmaOS-hostnamectl)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component hostnamectl — System hostname and identity management

## Usage
```bash
sigmaos-hostnamectl status
sigmaos-hostnamectl hostname
sigmaos-hostnamectl set-hostname <name>
sigmaos-hostnamectl set-pretty <name>
sigmaos-hostnamectl set-transient <name>
sigmaos-hostnamectl set-chassis <type>
sigmaos-hostnamectl set-os-version <ver>
sigmaos-hostnamectl set-kernel <release>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
