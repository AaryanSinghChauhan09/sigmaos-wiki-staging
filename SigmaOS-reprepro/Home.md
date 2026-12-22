# SigmaOS-reprepro

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
reprepro-compatible Debian archive manager: reprepro.conf parser (top-level fields, Update/Pull stanzas), pool/first-letter layout, dists/ index paths, Release header model, includedeb/includedsc/includechanges pool copy + conf/override component resolution + Packages/Sources/Contents/Release index + pdiff regeneration + by-hash index copies (Packages + Release level) + GPG InRelease/Release.gpg signing (apt signed-by verified)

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

## See Also
- [Registry entry](../Component-SigmaOS-reprepro.md)
- [SigmaOS Home](../Home)
