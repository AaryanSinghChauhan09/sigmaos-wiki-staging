# SigmaOS-dpkg-distaddfile

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-distaddfile — dpkg-distaddfile-compatible debian/files dist-list entry manager + .deb overlay packaging

## Usage
```bash
dpkg-distaddfile [<option>…] <filename> <section> <priority>
  -f<files-list-file>   write files here instead of debian/files
  -?, --help            show this help message
      --version         show the version
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-distaddfile.md)
- [SigmaOS Home](../Home)
