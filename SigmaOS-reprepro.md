# SigmaOS-reprepro

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component reprepro — reprepro-compatible Debian archive manager: reprepro.conf parser (top-level fields, Update/Pull stanzas), pool/first-letter layout, dists/ index paths, Release header model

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
