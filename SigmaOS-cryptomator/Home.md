# SigmaOS Cryptomator

Client-side encrypted vault manager for SigmaOS — vault state tracking,
lock/unlock lifecycle, and mount-point bookkeeping.

## Overview

Cryptomator vault management for SigmaOS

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
