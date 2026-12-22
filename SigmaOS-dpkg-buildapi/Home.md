# SigmaOS-dpkg-buildapi

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
dpkg-buildapi-compatible dpkg build API level reporter

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## Verification
265/265 differential scenarios byte-identical vs real dpkg-buildapi
1.22.6ubuntu6.6 (stdout/stderr/rc).

## See Also
- [Component page](../SigmaOS-dpkg-buildapi)
- [SigmaOS-dpkg-architecture](../SigmaOS-dpkg-architecture/Home)
- [SigmaOS Home](../Home)
