# SigmaOS-arch-installscripts

SigmaOS arch-installscripts component - Arch install scripts management and execution.

## Features

- Install script management (add, remove, list, show)
- Script phases: pre-install, post-install, pre-remove, post-remove, upgrade
- Script content storage with descriptions
- Phase-based script listing
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-installscripts.json` — registry loads at startup and auto-saves after `add`/`remove`, so state persists across CLI invocations; written atomically (temp file + rename) with owner-only `0600` permissions

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## CLI Usage

```sh
sigmaos-arch-installscripts add <name> <phase> <content> [description]
sigmaos-arch-installscripts remove <name>
sigmaos-arch-installscripts list
sigmaos-arch-installscripts list-phase <phase>
sigmaos-arch-installscripts show <name>
sigmaos-arch-installscripts save
sigmaos-arch-installscripts load
```

## License

GPL-3.0-or-later
