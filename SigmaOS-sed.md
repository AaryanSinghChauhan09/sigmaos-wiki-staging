# SigmaOS-sed

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component sed — sed stream editor: BRE/ERE scripts, s/// flags, line addressing, hold space, branches, in-place edit

## Usage
```bash
sigmaos-sed 's/foo/bar/g' file
sigmaos-sed -n '1,5p' file
sigmaos-sed -i 's/old/new/' file
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-sed](https://github.com/AaryanSinghChauhan09/SigmaOS-sed)

## See Also

- [Registry entry](Component-SigmaOS-sed.md)
- [Sub-wiki home](SigmaOS-sed/Home)
- [SigmaOS Home](Home)
