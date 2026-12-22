# SigmaOS-dpkg-scanpackages

- Full component guide: [SigmaOS-dpkg-scanpackages](../SigmaOS-dpkg-scanpackages)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
dpkg-scanpackages-compatible Packages index generator: File::Find .deb discovery, dpkg-deb control extraction, checksums, maintainer overrides, multiversion

## Usage
```bash
dpkg-scanpackages [<option>...] <binary-path> [<override-file> [<path-prefix>]] > Packages
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [SigmaOS-dpkg-scansources](../SigmaOS-dpkg-scansources)
