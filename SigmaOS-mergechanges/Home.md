# SigmaOS-mergechanges

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component mergechanges — mergechanges-compatible merger of .changes Architecture:/Binary:/Files:/Checksums-* fields: -d/-f/-i/-S modes, PGP-armor handling, awk dedup, set -e silent deaths (20+ differential cases byte-identical)

## Usage
```bash
mergechanges [-d] [-f] [-i|--indep] [-S|--source] <file1> <file2> [...]
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-mergechanges.md)
- [SigmaOS Home](../Home)
