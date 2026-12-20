# SigmaOS Boot Manager

SigmaOS boot entry management component.

## Features

- Boot entry management for BIOS/UEFI systems
- Multiple boot configuration support
- Boot order management

## Persistence

- JSON persistence at `$HOME/.config/sigmaos/boot.json` — written atomically (temp file + rename) with owner-only `0600` permissions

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
- [Registry entry](Component-SigmaOS-boot-manager)

Related SigmaOS **Boot** repositories:

- [SigmaOS-grub](SigmaOS-grub/Home) — GRUB bootloader configuration
- [SigmaOS-sigma-bootloader](SigmaOS-sigma-bootloader/Home) — Modular Rust bootloader
- [SigmaOS-secureboot](SigmaOS-secureboot/Home) — Secure Boot integration
