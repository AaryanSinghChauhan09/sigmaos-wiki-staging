# SigmaOS Driver Framework

SigmaOS driver framework for kernel device drivers.

## Features

- Driver registration framework
- Device discovery and enumeration
- Driver lifecycle management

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
- [SigmaOS-drivers](../SigmaOS-drivers/README.md) — Driver implementations
