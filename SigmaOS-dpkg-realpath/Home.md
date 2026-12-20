# SigmaOS-dpkg-realpath

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-realpath — dpkg-realpath-compatible userspace path canonicalizer with root prefix + .deb overlay packaging

## Usage
```bash
dpkg-realpath [<option>...] <pathname>
  -z, --zero                end output line with NUL, not newline
      --instdir <dir>       set the root directory
      --root <dir>          set the root directory
      --version             show the version
  -?, --help                show this help message
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-dpkg-realpath)
- [Full component guide](../SigmaOS-dpkg-realpath)

