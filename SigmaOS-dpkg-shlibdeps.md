# SigmaOS-dpkg-shlibdeps

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-shlibdeps — dpkg-shlibdeps-compatible shared library dependency resolver: analyses ELF binaries, resolves NEEDED libs via shlibs/symbols files, writes shlibs:Depends into debian/substvars

## Usage
```bash
sigmaos-dpkg-shlibdeps [<option>…] <executable>|-e<executable> [<option>…]
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibdeps](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibdeps)
