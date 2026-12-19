# SigmaOS-dpkg-scansources

- Full component guide: [SigmaOS-dpkg-scansources](../SigmaOS-dpkg-scansources)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Faithful Rust port of `dpkg-scansources` (dpkg 1.22.x): recursive `.dsc`
scanner emitting a Debian Sources index — deb822 parse, Source→Package
rename, checksum/Directory synthesis, three override-file types,
File::Find-faithful traversal, and perl-compatible diagnostics.
Differential-verified 118/118 scenarios byte-identical vs the reference
binary.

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
