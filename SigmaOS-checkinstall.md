# SigmaOS-checkinstall

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component checkinstall — checkinstall(8)-compatible install-manifest to .deb/dpkg-record generator

## Usage
```bash
checkinstall --root ./pkgroot --pkgname mypkg --pkgversion 1.0-1 build-deb
checkinstall --root ./pkgroot --pkgname mypkg status
checkinstall --root ./pkgroot --pkgname mypkg md5sums
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-checkinstall](https://github.com/AaryanSinghChauhan09/SigmaOS-checkinstall)

## See Also

- [Registry entry](Component-SigmaOS-checkinstall.md)
- [Sub-wiki home](SigmaOS-checkinstall/Home)
- [SigmaOS Home](Home)
