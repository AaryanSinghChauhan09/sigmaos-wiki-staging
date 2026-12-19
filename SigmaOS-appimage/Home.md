# SigmaOS-appimage

- Full component guide: [SigmaOS-appimage](../SigmaOS-appimage)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
An AppImage is an ELF runtime carrying an `AI` + type magic at offset 8 and an embedded SquashFS filesystem (`hsqs` magic). See [`appimage::inspect`] for details.

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-appimage.md)
- [SigmaOS Home](../Home)
