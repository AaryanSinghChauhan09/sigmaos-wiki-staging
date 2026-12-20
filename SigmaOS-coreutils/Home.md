# SigmaOS Coreutils

Core userland utility library for SigmaOS commands.

## Overview

SigmaOS Coreutils is the shared library backing the `sigmaos-*` command family: human-readable sizes, path split/join with lexical normalization, file helpers (read, line count, recursive size), tilde expansion, and filename validation.

## Features

- **human_size**: IEC units (KiB/MiB/GiB)
- **split_path / join_normalized**: path manipulation without filesystem access
- **read_text / count_lines / path_size**: buffered file helpers
- **expand_tilde / valid_filename**: input handling and sanitization

## Usage

```rust
use sigmaos_coreutils::{human_size, count_lines};

println!("{}", human_size(5 * 1024 * 1024)); // "5.0 MiB"
```

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS System Tools](../SigmaOS-system-tools/Home.md)
- [Registry entry](../Component-SigmaOS-coreutils)
- [Full component guide](../SigmaOS-coreutils)
- [SigmaOS Home](../Home)

