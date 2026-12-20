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

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-quilt)
- [Full component guide](../SigmaOS-quilt)

