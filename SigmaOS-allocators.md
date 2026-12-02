# SigmaOS Allocators

SigmaOS memory allocator component for kernel and userspace memory management.

## Features

- Memory allocation strategies
- Kernel allocator interfaces
- Userspace allocator configurations

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## License

GPL-3.0-or-later

## See Also

Related SigmaOS **Kernel** repositories:

- [SigmaOS-kernel](../SigmaOS-kernel/README.md) — Kernel design documentation
- [SigmaOS-memory-manager](../SigmaOS-memory-manager/README.md) — Memory management
