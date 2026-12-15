# SigmaOS-dpkg-buildapi

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Faithful Rust port of `dpkg-buildapi` — reports the dpkg build API
level from `Build-Depends*` (`dpkg-build-api (= N)`), with
`DPKG_BUILD_API` override. Full `Dpkg::Control`/`Dpkg::Deps` semantics:
deb822 stanza parsing, arch/profile-restricted deps, compression-aware
control loading, perl `die`/`warning` diagnostics and ANSI color.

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
