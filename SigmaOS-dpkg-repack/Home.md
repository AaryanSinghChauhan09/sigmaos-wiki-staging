# SigmaOS-dpkg-repack

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

dpkg-repack(1)-compatible repackager: installed package -> .deb archive

## Usage

```bash
dpkg-repack [options] <package> [...]
dpkg-repack --generate <package>
```

## Verification

113/114 differential scenarios byte-identical vs real dpkg-repack
1.52 (stdout/stderr/rc + generated trees); sole diff is intentional
`--version` branding. 23 unit tests; clippy/fmt clean.

## Build & Test

```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Component page](../SigmaOS-dpkg-repack)
- [SigmaOS-dpkg-query](../SigmaOS-dpkg-query/Home)
- [SigmaOS-dpkg-deb](../SigmaOS-dpkg-deb/Home)
