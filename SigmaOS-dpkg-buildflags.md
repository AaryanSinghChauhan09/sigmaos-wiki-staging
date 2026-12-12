# SigmaOS-dpkg-buildflags

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-buildflags — dpkg-buildflags-compatible build flags query/export tool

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

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildflags](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildflags)
