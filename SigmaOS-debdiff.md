# SigmaOS-debdiff

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component debdiff — debdiff-compatible comparison of .deb/.udeb/.changes/.dsc package sets: file-list diffs, moved/copied detection, wdiff control-file delegation, devscripts config + .deb overlay packaging

## Usage
```bash
debdiff [options] deb1.deb deb2.deb
debdiff [options] old.changes new.changes
debdiff [options] --from deb1a deb1b ... --to deb2a deb2b ...
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-debdiff](https://github.com/AaryanSinghChauhan09/SigmaOS-debdiff)

## See Also

- [Registry entry](Component-SigmaOS-debdiff.md)
- [Sub-wiki home](SigmaOS-debdiff/Home)
- [SigmaOS Home](Home)
