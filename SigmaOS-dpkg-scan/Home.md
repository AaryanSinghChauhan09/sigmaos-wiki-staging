# SigmaOS-dpkg-scan

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-scan — dpkg-scanpackages/dpkg-scanbinaries: Packages/Sources index generation from .deb/.dsc with checksum verification + .deb overlay packaging

## Usage
```bash
sigmaos-dpkg-scan scanbinaries <dir-of-.deb> [path-prefix]
sigmaos-dpkg-scan scanpackages <dir-of-.dsc> <directory>
sigmaos-dpkg-scan control <file.deb>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-scan.md)
- [SigmaOS Home](../Home)
