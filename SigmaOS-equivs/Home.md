# SigmaOS-equivs

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component equivs — equivs-style metapackage .deb builder from control files (ar/tar/gzip writer)

## Usage
```bash
sigmaos-equivs build <control> [-o out.deb] [--payload <dir>]
sigmaos-equivs check <control>
sigmaos-equivs filename <control>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-equivs.md)
- [SigmaOS Home](../Home)
