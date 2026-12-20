# SigmaOS-debclean

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component debclean — debclean-compatible build-artifact cleaner: classifier (debhelper stamps/logs/substvars/files/.deb/.changes/.dsc/.buildinfo/.pc/diff.gz), dry-run plan, root-confined apply + .deb overlay packaging

## Usage
```bash
debclean [dir]            # dry-run plan
debclean --yes [dir]      # remove
debclean --xclean --yes   # aggressive clean
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-debclean](https://github.com/AaryanSinghChauhan09/SigmaOS-debclean)

## See Also

- [Registry entry](Component-SigmaOS-debclean.md)
- [Sub-wiki home](SigmaOS-debclean/Home)
- [SigmaOS Home](Home)
