# SigmaOS-firewall-manager

- Full component guide: [SigmaOS-firewall-manager](../SigmaOS-firewall-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component firewall-manager — Firewall manager component for SigmaOS

## Usage
```bash
sigmaos-firewall-manager add <id> <action> <direction> <protocol> <dest> <port> <zone>
sigmaos-firewall-manager remove <id>
sigmaos-firewall-manager list [zone]
sigmaos-firewall-manager get <id>
sigmaos-firewall-manager enable <id>
sigmaos-firewall-manager disable <id>
sigmaos-firewall-manager evaluate <zone> <dir> <proto> <port> <src>
sigmaos-firewall-manager default-policy <zone> <action>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
