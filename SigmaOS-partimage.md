# SigmaOS-partimage

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Writes a self-describing image file: a fixed header (magic, source size, MD5 digest of the payload) followed by the raw bytes. Restore verifies the digest before writing, and `verify` re-checks an image against a device without modifying it.

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-partimage](https://github.com/AaryanSinghChauhan09/SigmaOS-partimage)

## See Also

- [Registry entry](Component-SigmaOS-partimage.md)
- [Sub-wiki home](SigmaOS-partimage/Home)
- [SigmaOS Home](Home)
