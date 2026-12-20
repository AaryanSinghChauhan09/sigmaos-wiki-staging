# SigmaOS Memory Manager

SigmaOS memory management component for kernel and userspace memory operations.

## Features

- Memory allocation management
- Virtual memory abstraction
- Memory barrier support
- Memory discipline enforcement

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
- [Registry entry](Component-SigmaOS-memory-manager)

Related SigmaOS **Kernel** repositories:

- [SigmaOS-kernel](SigmaOS-kernel/Home) — Kernel design documentation
- [SigmaOS-allocators](SigmaOS-allocators/Home) — Memory allocators
