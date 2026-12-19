# SigmaOS-filesystem

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component filesystem — Filesystem metadata journal — append-only WAL with CRC-32 records, commit/abort transactions, crash-recovery replay, and persistent store. Complements SigmaOS-vfs (mount tables/path resolution) with the durability layer.

## Usage
```bash
sigmaos-filesystem append <journal> <txn> create /path [dir] [--commit]
sigmaos-filesystem append <journal> <txn> unlink /path
sigmaos-filesystem append <journal> <txn> rename /from /to
sigmaos-filesystem append <journal> <txn> write /path <offset> <len>
sigmaos-filesystem append <journal> <txn> meta /path <key> <value>
sigmaos-filesystem replay  <journal>
sigmaos-filesystem records <journal>
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-filesystem](https://github.com/AaryanSinghChauhan09/SigmaOS-filesystem)

## See Also

- [Registry entry](Component-SigmaOS-filesystem.md)
- [Sub-wiki home](SigmaOS-filesystem/Home)
- [SigmaOS Home](Home)
