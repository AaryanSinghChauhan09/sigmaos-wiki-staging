# SigmaOS-security-audit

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
sigmaos-security-audit add <id> <type> <severity> <package> <version> [description] [url]
sigmaos-security-audit remove <id>
sigmaos-security-audit list
sigmaos-security-audit list-package <package>
sigmaos-security-audit list-severity <severity>
sigmaos-security-audit critical
sigmaos-security-audit stats
sigmaos-security-audit save
sigmaos-security-audit load
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-security-audit.md)
- [Sub-wiki home](SigmaOS-security-audit/Home)
- [SigmaOS Home](Home)
