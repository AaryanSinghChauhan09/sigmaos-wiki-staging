# SigmaOS-tempfile

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component tempfile — tempfile(1)-compatible safe temp file creator: TMPDIR, prefix/suffix/mode, literal -n names, O_EXCL collision retry (verified vs tempfile 5.17)

## Usage
```bash
tempfile [-d DIR] [-p PREFIX] [-s SUFFIX] [-m MODE] [-n FILE]
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-tempfile](https://github.com/AaryanSinghChauhan09/SigmaOS-tempfile)

## See Also

- [Registry entry](Component-SigmaOS-tempfile.md)
- [Sub-wiki home](SigmaOS-tempfile/Home)
- [SigmaOS Home](Home)
