# SigmaOS-audit-manager

- Full component guide: [SigmaOS-audit-manager](../SigmaOS-audit-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component audit-manager — Security audit event logging

## Usage
```bash
sigmaos-audit-manager record <id> <category> <action> <subject> <outcome> [target] [origin]
sigmaos-audit-manager get <id>
sigmaos-audit-manager list [category]
sigmaos-audit-manager by-subject <subject>
sigmaos-audit-manager by-outcome <outcome>
sigmaos-audit-manager verify
sigmaos-audit-manager stats
sigmaos-audit-manager max-events <n>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
