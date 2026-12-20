# SigmaOS POSIX

POSIX compatibility types and definitions for SigmaOS.

## Overview

SigmaOS-posix provides the POSIX-facing type surface — errno values, path handling, and stat structures — that lets POSIX-oriented code and tools target SigmaOS interfaces without each component redefining them.

## Features

- **Errno definitions**: POSIX error number constants and mapping
- **Path types**: POSIX path representation and manipulation helpers
- **Stat structures**: file metadata layouts matching POSIX expectations

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS VFS](../SigmaOS-vfs/Home.md)
- [Registry entry](../Component-SigmaOS-posix)
- [Full component guide](../SigmaOS-posix)
- [SigmaOS Home](../Home)

