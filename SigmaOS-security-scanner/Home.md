# SigmaOS-security-scanner

- Full component guide: [SigmaOS-security-scanner](../SigmaOS-security-scanner)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component security-scanner — Security Scanner security scanner compatibility layer for SigmaOS

## Usage
```bash
sigmaos-security-scanner targets
sigmaos-security-scanner add-target <name> <type>
sigmaos-security-scanner remove-target <name>
sigmaos-security-scanner scan <name>
sigmaos-security-scanner findings [min-severity]
sigmaos-security-scanner resolve <id>
sigmaos-security-scanner add-cve <id> <affected>
sigmaos-security-scanner add-malware <sig>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
