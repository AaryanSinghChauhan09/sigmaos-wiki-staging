# SigmaOS Cryptomator

Client-side encrypted vault manager for SigmaOS — vault state tracking,
lock/unlock lifecycle, and mount-point bookkeeping.

## Overview

`sigmaos-cryptomator` manages encrypted vault registrations for SigmaOS.
Each vault records its storage path, optional mount path, and state
(`Locked`, `Unlocked`, `Missing`). State persists as JSON under
`$XDG_STATE_HOME/sigmaos/cryptomator.json` (default
`~/.local/state/sigmaos/cryptomator.json`).

Backed by the `sigmaos_cryptomator` library (`CryptomatorManager`,
`CryptomatorVault`, `VaultState`), which enforces vault-state transitions:
double-unlock and locking a locked vault are rejected.

- **Category**: tools / security
- **Language**: Rust (`#![forbid(unsafe_code)]`)
- **License**: GPL-3.0-or-later

## Commands

| Command | Description |
|---|---|
| `sigmaos-cryptomator add <name> <path>` | Register a vault at a storage path |
| `sigmaos-cryptomator unlock <name> <mount>` | Unlock a vault at a mount path |
| `sigmaos-cryptomator lock <name>` | Lock a vault (clears mount path) |
| `sigmaos-cryptomator list` | List all vaults with state and mount |
| `sigmaos-cryptomator status` | Vault/unlocked counts and state path |

## Library API

- `CryptomatorVault::new(name, path)` — create a locked vault
- `vault.unlock(mount)` / `vault.lock()` — state transitions
- `CryptomatorManager::{add_vault, get_vault, get_vault_mut, unlocked_vaults, vaults}`

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-cryptomator](https://github.com/AaryanSinghChauhan09/SigmaOS-cryptomator)
- [SigmaOS Wiki Staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging)

## See Also
- [Registry entry](../Component-SigmaOS-cryptomator)
- [Full component guide](../SigmaOS-cryptomator)
- [SigmaOS Home](../Home)
