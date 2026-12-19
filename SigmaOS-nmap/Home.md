# SigmaOS-nmap

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component nmap — SigmaOS nmap-inspired network scanning and discovery tool with port scanning and service detection

## Usage
```bash
sigmaos-nmap scan <ip>              # Scan a single host
sigmaos-nmap scan-range <start> <end>  # Scan an IP range
sigmaos-nmap status                 # Show scanner status
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-nmap.md)
- [SigmaOS Home](../Home)
