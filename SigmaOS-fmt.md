# SigmaOS-fmt

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component fmt — Reflows plain-text paragraphs with configurable width, indentation modes, and prefix filtering

## Usage
```bash
sigmaos-fmt -w 72 document.txt
cat document.txt | sigmaos-fmt -u
sigmaos-fmt --prefix='> ' notes.txt
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-fmt](https://github.com/AaryanSinghChauhan09/SigmaOS-fmt)

## See Also

- [Registry entry](Component-SigmaOS-fmt.md)
- [Sub-wiki home](SigmaOS-fmt/Home)
- [SigmaOS Home](Home)
