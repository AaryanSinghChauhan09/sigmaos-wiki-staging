# SigmaOS-dpkg-vendor

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-vendor — dpkg-vendor-compatible Debian vendor identification tool + .deb overlay packaging

## Usage
```bash
dpkg-vendor [<option>…] [<command>]
  --is <vendor>           true if current vendor is <vendor>
  --derives-from <vendor> true if current vendor derives from <vendor>
  --query <field>         print vendor-specific field
  --vendor <vendor>       assume <vendor> is the current vendor
  --help / --version
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-vendor)
- [SigmaOS-dpkg-scan](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scan)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-vendor](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-vendor)
