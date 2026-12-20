# SigmaOS-dpkg-buildflags

- Full component guide: [SigmaOS-dpkg-buildflags](../SigmaOS-dpkg-buildflags)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-buildflags — dpkg-buildflags-compatible build flags query/export tool + .deb overlay packaging

## Usage
```bash
sigmaos-dpkg-buildflags --dump                 # all flags KEY=value
sigmaos-dpkg-buildflags --get CFLAGS           # single flag
sigmaos-dpkg-buildflags --origin CFLAGS        # vendor|system|user|env
sigmaos-dpkg-buildflags --status               # full status report
sigmaos-dpkg-buildflags --query                # deb822 format
sigmaos-dpkg-buildflags --query-features hardening
sigmaos-dpkg-buildflags --list                 # supported flag names
sigmaos-dpkg-buildflags --export=sh|make|cmdline|configure
```

## Build & Test
```sh
cargo build
cargo test
```

## Debian parity

Faithful port of `dpkg-buildflags` 1.22.6 — vendor feature tables, DEB_* overrides, buildflags.conf parsing, and all query/export actions. Differential-verified 100/100 byte-identical scenarios vs the reference tool.

## See Also
- [SigmaOS Home](../Home)
