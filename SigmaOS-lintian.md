# SigmaOS-lintian

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component lintian — lintian-inspired Debian package policy checker — source dirs (debian/control, deps, changelog) and .deb binaries (control fields, file modes, paths, md5sums/conffiles) + .deb overlay packaging

## Usage
```bash
cargo run -- path/to/package-root          # source package
cargo run -- --deb package_1.0_amd64.deb   # binary package
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-lintian](https://github.com/AaryanSinghChauhan09/SigmaOS-lintian)

## See Also

- [Registry entry](Component-SigmaOS-lintian.md)
- [Sub-wiki home](SigmaOS-lintian/Home)
- [SigmaOS Home](Home)
