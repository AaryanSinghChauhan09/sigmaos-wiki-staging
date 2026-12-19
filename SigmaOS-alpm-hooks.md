# SigmaOS-alpm-hooks

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Arch runs executables from `/etc/pacman.d/hooks/` before and after package transactions. This crate models that mechanism: hooks declare when they run and receive transaction details on stdin.

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-alpm-hooks](https://github.com/AaryanSinghChauhan09/SigmaOS-alpm-hooks)
