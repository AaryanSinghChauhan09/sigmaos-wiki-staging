# SigmaOS-toolchain

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Defines the build targets SigmaOS produces and the flags/linker settings each requires: - `x86_64-unknown-none` — bare-metal kernel (no libc, no OS) - `x86_64-unknown-linux-gnu` — hosted userland tools - `aarch64-unknown-none` — ARM64 bare-metal kernel

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-toolchain](https://github.com/AaryanSinghChauhan09/SigmaOS-toolchain)

## See Also

- [Registry entry](Component-SigmaOS-toolchain.md)
- [Sub-wiki home](SigmaOS-toolchain/Home)
- [SigmaOS Home](Home)
