# SigmaOS Scheduler

SigmaOS process scheduler component for task scheduling and CPU management.

## Features

- Process scheduling algorithms
- CPU affinity management
- Priority inversion avoidance
- Efficient scheduling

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
- [SigmaOS-interrupt](../SigmaOS-interrupt/README.md) — Interrupt handling
