# SigmaOS-dpkg-architecture

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-architecture — Resolves build, host, and target architecture names, GNU tuples, and multiarch paths

## Usage
```bash
tools-sigmaos.sh -a arm64 -q DEB_HOST_MULTIARCH
tools-sigmaos.sh -t aarch64-linux-gnu -q DEB_HOST_ARCH
tools-sigmaos.sh -L
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture)
