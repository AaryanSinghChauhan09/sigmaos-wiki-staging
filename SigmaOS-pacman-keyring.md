# SigmaOS-pacman-keyring

Arch Linux keyring management for GPG keys.

## Description

SigmaOS component for managing Arch Linux GPG keys used for package signing. Provides CLI commands to add, remove, list, and filter keys by status.

## Features

- GPG key management with ID, fingerprint, name, email
- Key status tracking (Unknown, Revoked, Expired, Valid)
- Filter valid and revoked keys
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-keyring.json`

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

# Remove a key
sigmaos-pacman-keyring remove 12345678
```

## Commands

- `add <id> <fingerprint> <name> <email> <status>` - Add a GPG key
- `remove <id>` - Remove a key by ID
- `list` - List all keys
- `list-valid` - List only valid keys
- `list-revoked` - List only revoked keys
- `path` - Show state file path

## Configuration

The component stores its state in `$XDG_STATE_HOME/sigmaos/arch-keyring.json` (typically `~/.local/state/sigmaos/arch-keyring.json`). This can be overridden with the `SIGMAOS_ARCH_KEYRING_FILE` environment variable.

## See Also
- [Registry entry](Component-SigmaOS-pacman-keyring)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-repo-conf](SigmaOS-repo-conf.md)
- [SigmaOS-reflector](SigmaOS-reflector.md)

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions
