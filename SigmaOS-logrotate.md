# SigmaOS-logrotate

SigmaOS log rotation manager for automated log file rotation, compression, and cleanup.

## Overview

SigmaOS-logrotate provides comprehensive log rotation management for SigmaOS, enabling automated rotation of log files based on time or size, with compression and pre/post-rotation hooks.

## Features

- **Rotation Rules**: Per-log rules with path, rotate count, and size limits
- **Frequency-Based Rotation**: Daily, weekly, monthly, yearly, or size-based rotation
- **Compression Support**: Gzip, Bzip2, Xz, Zstd, Lz4, or none
- **Custom Commands**: Compress/uncompress command overrides
- **File Creation Control**: Mode, owner, group for recreated log files
- **Date Extensions**: Date-based suffixes on rotated logs
- **Pre/Post-Rotate Hooks**: Run commands before/after rotation (e.g., reload services)
- **Rotation Detection**: Identify rules needing rotation based on last rotation time
- **JSON Persistence**: State saved to `~/.local/state/sigmaos/logrotate.json`

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Serde/serde_json for serialization
- Chrono for timestamps
- Thiserror for error handling
- JSON-based state persistence
- Comprehensive unit tests (12 tests)
- CLI with 11 commands

## CLI Commands

```
sigmaos-logrotate add <id> <path> <rotate_count> <size_mb>
sigmaos-logrotate remove <id>
sigmaos-logrotate list
sigmaos-logrotate list-needing-rotation
sigmaos-logrotate rotate <id>
sigmaos-logrotate rotate-all
sigmaos-logrotate set-frequency <id> <freq>
sigmaos-logrotate set-compression <id> <method>
sigmaos-logrotate enable
sigmaos-logrotate disable
sigmaos-logrotate status
sigmaos-logrotate path
```

## Rotation Frequencies

- `daily` — Rotate once per day
- `weekly` — Rotate once per week
- `monthly` — Rotate once per month
- `yearly` — Rotate once per year
- `size` — Rotate when size threshold is reached
- Custom frequency strings are also supported

## Compression Methods

- `none` — No compression
- `gzip` — Gzip compression (default)
- `bzip2` — Bzip2 compression
- `xz` — XZ compression
- `zstd` — Zstandard compression
- `lz4` — LZ4 compression

## See Also
- [Registry entry](Component-SigmaOS-logrotate)

- [SigmaOS-system-logger](./SigmaOS-system-logger/Home)
- [SigmaOS-system-monitor](./SigmaOS-system-monitor.md)
- [SigmaOS-paccache](./SigmaOS-paccache.md)
