# SigmaOS-dpkg-split

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-split — dpkg-split(1)-compatible .deb archive splitter/joiner: -s/-j/-I/-a/-l/-d, depot accumulation, --partsize/--msdos + .deb overlay packaging

## Usage
```bash
dpkg-split -s [-S kibs] [-a arch] [--msdos] [-o prefix] file.deb
dpkg-split -j [-o output.deb] part.1ofN.deb part.2ofN.deb ...
dpkg-split -I part.1ofN.deb ...        # part descriptor info
dpkg-split -a [-d depotdir] [-o out] part.NofM.deb   # auto accumulate
dpkg-split -l [-d depotdir]            # list unmatched depot parts
dpkg-split -d [-d depotdir] [pkg...]   # discard depot parts
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-split)
- [SigmaOS-dpkg](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-split](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-split)
