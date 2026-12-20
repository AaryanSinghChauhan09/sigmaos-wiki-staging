# SigmaOS-dget

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dget — dget-compatible Debian source fetcher: spec parsing, .dsc/.changes Files: extraction, Sources-index resolution, download mode, Checksums-*/Files: + .asc/gpgv verification, dpkg-deb overlay packaging

## Usage
```bash
dget foo_1.2-1.dsc [--base=URL]   # enumerate Files: downloads
dget http://x/y.deb               # pass-through URL
dget foo=1.2-1                    # pool candidates
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dget](https://github.com/AaryanSinghChauhan09/SigmaOS-dget)

## See Also

- [Registry entry](Component-SigmaOS-dget.md)
- [Sub-wiki home](SigmaOS-dget/Home)
- [SigmaOS Home](Home)
