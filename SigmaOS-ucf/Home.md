# SigmaOS-ucf

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
ucf-compatible conffile manager: md5sum state registry, debconf prompting, three-way merge, dpkg-divert awareness

## Usage
```bash
cargo run --release -- --help
```

## Build & Test
```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](../Component-SigmaOS-ucf.md)
- [SigmaOS Home](../Home)
