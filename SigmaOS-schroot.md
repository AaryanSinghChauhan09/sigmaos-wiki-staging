# SigmaOS-schroot

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component schroot — schroot-compatible chroot configuration model: conf groups + chroot.d files, access checks

## Usage
```bash
schroot list                       # all configured chroots
schroot show NAME                  # one config
schroot allowed USER               # chroots USER may enter
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-schroot](https://github.com/AaryanSinghChauhan09/SigmaOS-schroot)

## See Also

- [Registry entry](Component-SigmaOS-schroot.md)
- [Sub-wiki home](SigmaOS-schroot/Home)
- [SigmaOS Home](Home)
