# SigmaOS-arch-security

SigmaOS arch-security component - Arch package security audit tool.

## Features

- Vulnerability tracking (CVE, XSA, SSA)
- Severity levels (critical, high, medium, low, info)
- Package-based vulnerability listing
- Severity-based vulnerability listing
- Critical vulnerability quick access
- Security statistics dashboard
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-security.json`

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## CLI Usage

```sh
sigmaos-arch-security add <id> <type> <severity> <package> <version> [description] [url]
sigmaos-arch-security remove <id>
sigmaos-arch-security list
sigmaos-arch-security list-package <package>
sigmaos-arch-security list-severity <severity>
sigmaos-arch-security critical
sigmaos-arch-security stats
sigmaos-arch-security save
sigmaos-arch-security load
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions
