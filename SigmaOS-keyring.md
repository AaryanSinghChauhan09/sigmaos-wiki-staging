# SigmaOS-keyring

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component keyring — freedesktop Secret Service keyring manager with lock/unlock semantics, attribute search, and JSON persistence.

## Features
- Keyring collections (login, session, custom)
- Secret items with attributes and content types
- Lock/unlock semantics (login keyring starts locked)
- Attribute-based search
- JSON persistence at `$SIGMAOS_KEYRING_FILE` or `~/.local/share/sigmaos/keyring.json` — written atomically (temp file + rename) with owner-only `0600` permissions
- Safe defaults: secrets never logged

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-pacman-keyring](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman-keyring)
