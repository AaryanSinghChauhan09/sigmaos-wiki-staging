# SigmaOS-dpkg-shlibs

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-shlibs — Inspects ELF objects, resolves shared-library paths, and parses symbol metadata + .deb overlay packaging

## Usage
```bash
tools-sigmaos.sh elf-format /usr/bin/env
tools-sigmaos.sh is-elf /usr/bin/env
tools-sigmaos.sh demangle _Z3foov
tools-sigmaos.sh library-paths
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-shlibs)
- [SigmaOS-dpkg-architecture](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture)
- [SigmaOS-dpkg](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibs](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibs)
