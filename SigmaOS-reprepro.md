# SigmaOS-reprepro

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component reprepro — reprepro-compatible Debian archive manager: reprepro.conf parser, pool/dists layout, Release header model, includedeb/includedsc/includechanges/update ingestion+fetch, Packages/Sources/Contents indices + pdiffs, by-hash, GPG signing, conf/override component resolution

## Usage
```bash
reprepro show [--conf=FILE]     # parse summary
reprepro indices [--conf=FILE]  # every index path the repo should contain
reprepro release [--conf=FILE]  # Release header fields
reprepro pool COMPONENT NAME FILE
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-reprepro](https://github.com/AaryanSinghChauhan09/SigmaOS-reprepro)

## See Also

- [Registry entry](Component-SigmaOS-reprepro.md)
- [Sub-wiki home](SigmaOS-reprepro/Home)
- [SigmaOS Home](Home)
