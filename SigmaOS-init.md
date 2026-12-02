# SigmaOS Init

SigmaOS init system component for process initialization and service management.

## Features

- Process initialization
- Service management
- Boot process coordination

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

Related SigmaOS **System** repositories:

- [SigmaOS-init-systemd](../SigmaOS-init-systemd/README.md) — Systemd service units
- [SigmaOS-init-openrc](../SigmaOS-init-openrc/README.md) — OpenRC init scripts
- [SigmaOS-init-runit](../SigmaOS-init-runit/README.md) — Runit service directories
