# SigmaOS-a2x

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component a2x — a2x-compatible asciidoc toolchain driver: backend registry (docbook45/5, xhtml11, htmlhelp, manpage, text, pdf) with aliases, -a/-D attribute model, doctype validation, asciidoc/xmlto/dblatex argv + output-name resolution

## Usage
```bash
a2x -b manpage -d book -a sectnums= guide.adoc
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-a2x](https://github.com/AaryanSinghChauhan09/SigmaOS-a2x)

## See Also

- [Registry entry](Component-SigmaOS-a2x.md)
- [Sub-wiki home](SigmaOS-a2x/Home)
- [SigmaOS Home](Home)
