# SigmaOS-paccache

SigmaOS package cache manager for efficient package caching and cleanup.

## Overview

SigmaOS-paccache provides comprehensive package cache management for SigmaOS, enabling efficient caching of downloaded packages with automatic cleanup of stale and least-recently-used packages.

## Features

- **Package Caching**: Cache packages with name, version, size, path
- **Checksum Support**: Optional checksum verification for cached packages
- **Access Tracking**: Track package access count and last accessed time
- **Staleness Detection**: Identify packages not accessed in 30 days
- **LRU Cleanup**: Remove least-recently-used packages when cache is full
- **Auto Cleanup**: Automatically clean up when cache reaches threshold
- **Cache Limits**: Configurable maximum cache size in GB
- **Cleanup Threshold**: Configurable percentage threshold for cleanup
- **JSON Persistence**: State saved to `~/.local/state/sigmaos/paccache.json`

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Serde/serde_json for serialization
- Chrono for timestamps
- Thiserror for error handling
- JSON-based state persistence
- Comprehensive unit tests (15 tests)
- CLI with 15+ commands

## CLI Commands

```
sigmaos-paccache add <name> <version> <size> <path>
sigmaos-paccache remove <name> <version>
sigmaos-paccache get <name> <version>
sigmaos-paccache list
sigmaos-paccache list-by-name <name>
sigmaos-paccache record-access <name> <version>
sigmaos-paccache stats
sigmaos-paccache cleanup-stale
sigmaos-paccache cleanup-threshold
sigmaos-paccache set-max-size <gb>
sigmaos-paccache set-threshold <percent>
sigmaos-paccache enable-auto-cleanup
sigmaos-paccache disable-auto-cleanup
sigmaos-paccache clear
sigmaos-paccache path
```

## Data Structures

- **CachedPackage**: Name, version, size, path, checksum, cached_at, last_accessed, access_count
- **CacheConfig**: Max size, packages map, cleanup threshold, auto cleanup, timestamps
- **CacheManager**: Config and cache path
- **CacheStats**: Total packages, total size, max size, usage percent, is full, stale count

## Usage Example

```bash
# Add a package to cache
sigmaos-paccache add kernel 6.0 1000000 /var/cache/kernel-6.0.tar.gz

# List all cached packages
sigmaos-paccache list

# Record package access
sigmaos-paccache record-access kernel 6.0

# Show cache statistics
sigmaos-paccache stats

# Clean up stale packages
sigmaos-paccache cleanup-stale

# Set max cache size to 20 GB
sigmaos-paccache set-max-size 20
```

## Development

```bash
cargo build
cargo test
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-paccache.md)
- [Sub-wiki home](SigmaOS-paccache/Home)
- [SigmaOS Home](Home)
