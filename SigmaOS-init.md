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
- [Registry entry](Component-SigmaOS-init)

Related SigmaOS **System** repositories:

- [SigmaOS-init-systemd](SigmaOS-init-systemd/Home) — Systemd service units
- [SigmaOS-init-openrc](SigmaOS-init-openrc/Home) — OpenRC init scripts
- [SigmaOS-init-runit](SigmaOS-init-runit/Home) — Runit service directories
