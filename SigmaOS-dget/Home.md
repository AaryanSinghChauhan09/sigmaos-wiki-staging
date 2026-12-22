# SigmaOS-dget

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
dget-compatible Debian source fetcher: package-spec parsing (.dsc/.changes/URL/pkg=version), Files: field extraction, Sources-index resolution, ordered download URLs, curl/wget download mode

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

## See Also
- [Registry entry](../Component-SigmaOS-dget.md)
- [SigmaOS Home](../Home)
