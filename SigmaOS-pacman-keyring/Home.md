# SigmaOS-pacman-keyring

- Full component guide: [SigmaOS-pacman-keyring](../SigmaOS-pacman-keyring)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component pacman-keyring — GPG key management for SigmaOS package signing

## Usage
```bash
# Add a key
sigmaos-pacman-keyring add 12345678 ABCD1234EFGH5678 "SigmaOS Developer" dev@sigmaos.org valid
# List all keys
sigmaos-pacman-keyring list
# List valid keys only
sigmaos-pacman-keyring list-valid
# List revoked keys
sigmaos-pacman-keyring list-revoked
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
