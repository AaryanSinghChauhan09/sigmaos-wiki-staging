# SigmaOS Changelog

SigmaOS changelog management for rolling releases.

## Features

- Version entry management with categorized changes
- Markdown rendering for release notes
- JSON persistence at `$XDG_STATE_HOME/sigmaos/changelog.json` — written atomically (temp file + rename) with owner-only `0600` permissions

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## Usage

```bash
sigmaos-changelog add 2024.12.01
sigmaos-changelog list
sigmaos-changelog render
sigmaos-changelog path
```

## License

GPL-3.0-or-later

## See Also
- [Registry entry](Component-SigmaOS-changelog)

Related SigmaOS **System** repositories:

- [SigmaOS-installer-config](SigmaOS-installer-config/Home) — Arch Linux installer
- [SigmaOS-pacstrap](SigmaOS-pacstrap/Home) — Pacstrap wrapper
- [SigmaOS-chroot](SigmaOS-chroot/Home) — Arch chroot management
