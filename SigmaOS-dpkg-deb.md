# SigmaOS-dpkg-deb

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
`dpkg-deb(1)`-compatible `.deb` archive build/inspect/extract tool.
Full `ar`+`tar` handling with GNU-format tar headers (6-digit
checksums, 10240-byte blocking factor, longname/link extensions),
control.tar `parsedb` port (field validation, dependency/version
parsing, maintainer-script permission gate), conffiles and
`db-fsys`-style metadata emission, and `--showformat` virtual-field
templates (`${binary:Package}`, `${source:Package}`, `${db:Status-*}`,
namespaces, width/justify, `\n`/`\t` escapes).

Full option surface: `-b/--build`, `-c/--contents`, `-I/--info`,
`-f/--field`, `-W/--show`, `-e/--control`, `-x/--extract`,
`-X/--vextract`, `-R/--raw-extract`, `--ctrl-tarfile`,
`--fsys-tarfile`, `--deb-format`, `--root-owner-group`, `--nocheck`,
`--showformat`, `--threads-max`, `--[no-]uniform-compression`,
`-z#`/`-Z<gzip|xz|zstd|none>` compression, `SOURCE_DATE_EPOCH`
timestamp pinning, `-v/-D`, and the dpkg-style usage-error catalog.

## Verification
Differential-tested vs Ubuntu `dpkg-deb` 1.22.6ubuntu6.6 across 103
cases — archive listings, control dumps, field output, extraction,
build output (tar payloads byte-identical under fixed epoch), error
paths, and exit codes all match. 15 AAA integration tests.

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-deb)
- [SigmaOS-dpkg-query](SigmaOS-dpkg-query.md) — package database query tool
- [SigmaOS-dpkg](SigmaOS-dpkg.md) — package manager core
- [SigmaOS Home](Home)

---
Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-deb](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-deb)
