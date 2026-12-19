# SigmaOS-vpn-manager

- Full component guide: [SigmaOS-vpn-manager](../SigmaOS-vpn-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component vpn-manager — VPN profile and connection management

## Usage
```bash
sigmaos-vpn-manager status
sigmaos-vpn-manager profiles
sigmaos-vpn-manager add <name> <proto> <endpoint>
sigmaos-vpn-manager remove <name>
sigmaos-vpn-manager connect <name>
sigmaos-vpn-manager disconnect
sigmaos-vpn-manager traffic <tx> <rx>
sigmaos-vpn-manager fail <reason>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
