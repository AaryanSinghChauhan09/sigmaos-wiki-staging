# SigmaOS-dpkg-scanpackages

- Full component guide: [SigmaOS-dpkg-scanpackages](../SigmaOS-dpkg-scanpackages)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-scanpackages — faithful Rust port of the
reference `dpkg-scanpackages` (dpkg 1.22.x): File::Find `.deb`
discovery, `dpkg-deb -I` control extraction, md5/sha1/sha256
checksums, maintainer override files, `-e` extra overrides, `-M`
X-Medium, `--multiversion`, Getopt::Long quirks, and perl `$!`/`$?`
diagnostic semantics.

## Usage
```bash
dpkg-scanpackages [<option>...] <binary-path> [<override-file> [<path-prefix>]] > Packages
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [SigmaOS-dpkg-scansources](../SigmaOS-dpkg-scansources)
