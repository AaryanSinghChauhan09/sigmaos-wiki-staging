# SigmaOS-dpkg-genchanges

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
dpkg-genchanges-compatible .changes file generator

## Build & Test
```sh
cargo build
cargo test
```

## Verification

75/75 differential scenarios byte-identical vs real
dpkg-genchanges 1.22.6 across 6 fixture projects (stdout/stderr/rc +
.changes/.buildinfo artifact bytes) — changelog formats, substvars,
field ordering, udeb/automatic packages, trailers, warnings.

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-genchanges.md)
- [SigmaOS Home](../Home)
