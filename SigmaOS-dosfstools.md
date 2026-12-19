# SigmaOS-dosfstools

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dosfstools — dosfstools(1)-compatible mkfs.fat filesystem creator

## Usage
```bash
mkfs-fat [OPTIONS] DEVICE [SECTORS|SIZE]
  -F 12|16|32   filesystem type (default: auto)
  -n LABEL      volume label
  -S N          sectors per cluster
  -f N          number of FATs (default 2)
  -r N          root directory entries (FAT12/16)
  -v            verbose
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dosfstools](https://github.com/AaryanSinghChauhan09/SigmaOS-dosfstools)

## See Also

- [Registry entry](Component-SigmaOS-dosfstools.md)
- [Sub-wiki home](SigmaOS-dosfstools/Home)
- [SigmaOS Home](Home)
