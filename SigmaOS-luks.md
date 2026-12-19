# SigmaOS-luks

LUKS disk encryption manager for SigmaOS, now implemented in Rust.

## Overview

SigmaOS-luks provides comprehensive LUKS disk encryption management for SigmaOS, supporting multiple encryption ciphers, hash algorithms, and volume management operations.

## Features

- **Cipher Support**: AES-XTS-Plain64, AES-XTS-Benbi, AES-CBC-Plain, AES-CTR-Plain64, Serpent-XTS-Plain64, Twofish-XTS-Plain64
- **Hash Algorithms**: SHA256, SHA512, SHA1, Blake2b
- **LUKS Configuration**: Cipher, key size, hash, iterations, LUKS version
- **Volume Management**: Add, remove, open, close encrypted volumes
- **Mount Management**: Set mount points for encrypted volumes
- **Device Management**: Register, unregister, format LUKS devices
- **JSON Persistence**: State saved to `~/.local/state/sigmaos/luks.json`

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Serde/serde_json for serialization
- Chrono for timestamps
- Thiserror for error handling
- JSON-based state persistence
- Comprehensive unit tests (14 tests)
- CLI with 15+ commands

## CLI Commands

```
sigmaos-luks register <device>
sigmaos-luks unregister <device>
sigmaos-luks list
sigmaos-luks format <device>
sigmaos-luks add-volume <device> <name>
sigmaos-luks remove-volume <device> <name>
sigmaos-luks open <device> <name>
sigmaos-luks close <device> <name>
sigmaos-luks set-mount <device> <name> <path>
sigmaos-luks list-volumes
sigmaos-luks list-open
sigmaos-luks is-luks <device>
sigmaos-luks enable
sigmaos-luks disable
sigmaos-luks status
```

## Data Structures

- **Cipher**: Encryption algorithm enum
- **HashAlgorithm**: Key derivation hash enum
- **LuksConfig**: Cipher, key size, hash, iterations, LUKS version
- **EncryptedVolume**: Device, name, config, status, mount point
- **LuksDevice**: Device path, LUKS status, volumes list
- **LuksState**: Devices map, default config, enabled status

## Usage Example

```bash
# Register a device
sigmaos-luks register /dev/sda1

# Format device with LUKS
sigmaos-luks format /dev/sda1

# Add encrypted volume
sigmaos-luks add-volume /dev/sda1 mydata

# Open volume
sigmaos-luks open /dev/sda1 mydata

# Set mount point
sigmaos-luks set-mount /dev/sda1 mydata /mnt/mydata

# List open volumes
sigmaos-luks list-open
```

## Development

```bash
cargo build
cargo test
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-luks.md)
- [Sub-wiki home](SigmaOS-luks/Home)
- [SigmaOS Home](Home)
