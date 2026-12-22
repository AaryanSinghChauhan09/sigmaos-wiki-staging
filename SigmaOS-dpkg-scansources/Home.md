# SigmaOS-dpkg-scansources

- Full component guide: [SigmaOS-dpkg-scansources](../SigmaOS-dpkg-scansources)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
dpkg-scansources-compatible Sources index generator: .dsc parsing, Source->Package rename, Directory/checksum synthesis (verified vs dpkg 1.22)

## Usage
```bash
dpkg-scansources source-dir > Sources
```

## Build & Test
```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Home](../Home)
