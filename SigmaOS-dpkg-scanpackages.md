# SigmaOS-dpkg-scanpackages

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-scanpackages — dpkg-scanpackages-compatible Packages index generator: .deb control extraction (ar+tar+gz/xz/zst), checksums, sorted deb822 output

## Usage
```bash
dpkg-scanpackages binary-dir [override-file] > Packages
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scanpackages](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scanpackages)
