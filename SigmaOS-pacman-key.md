# SigmaOS-pacman-key

GPG keyring management for SigmaOS package signatures, wrapping Arch
Linux `pacman-key` (pacman-contrib).

## Overview

`sigmaos-pacman-key` provides a SigmaOS-native interface to the pacman
keyring used to verify package signatures: initialize the keyring,
populate Arch keys, list/add/remove keys, and refresh.

## Usage

```bash
sigmaos-pacman-key <command> [args]
```

## Commands

| Command | Description |
|---------|-------------|
| `init` | Initialize the pacman keyring (`pacman-key --init`) |
| `populate` | Populate from Arch Linux keys (`--populate archlinux`) |
| `list` | List keys in the keyring |
| `add <keyid>` | Receive a key (`--recv-keys`) |
| `remove <keyid>` | Delete a key (`--delete`) |
| `refresh` | Refresh keys from keyservers |
| `verify <pkg>` | Verify a package's signature (`pacman -Qip`) |

Most operations require `sudo`. Exact subcommands are shown by
`sigmaos-pacman-key --help`.

## See Also
- [Registry entry](Component-SigmaOS-pacman-key)

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-repo-add](SigmaOS-repo-add.md)
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md)
