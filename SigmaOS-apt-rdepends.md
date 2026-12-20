# SigmaOS-apt-rdepends

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component apt-rdepends — apt-rdepends(1)-compatible recursive dependency walker + .deb overlay packaging

## Usage
```bash
apt-rdepends bash                 # what bash needs
apt-rdepends -r libc6             # what needs libc6
apt-rdepends -f depends,recommends -d 3 bash
apt-rdepends --avail=pools.txt bash   # offline data source
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-apt-rdepends](https://github.com/AaryanSinghChauhan09/SigmaOS-apt-rdepends)

## See Also

- [Registry entry](Component-SigmaOS-apt-rdepends.md)
- [Sub-wiki home](SigmaOS-apt-rdepends/Home)
- [SigmaOS Home](Home)
