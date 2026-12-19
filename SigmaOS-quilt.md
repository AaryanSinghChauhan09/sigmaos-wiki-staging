# SigmaOS-quilt

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component quilt — quilt-compatible patch-series stack manager

## Usage
```bash
quilt series
quilt push          # apply next patch
quilt pop           # reverse top patch
quilt push -a       # apply all remaining
quilt new fix.patch
quilt import name.patch file.diff
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-quilt](https://github.com/AaryanSinghChauhan09/SigmaOS-quilt)

## See Also

- [Registry entry](Component-SigmaOS-quilt.md)
- [Sub-wiki home](SigmaOS-quilt/Home)
- [SigmaOS Home](Home)
