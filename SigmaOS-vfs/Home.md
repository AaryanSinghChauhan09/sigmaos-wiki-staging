# SigmaOS VFS

Virtual filesystem layer for SigmaOS: mount table and canonical path resolution.

## Overview

Virtual filesystem layer: mount table, canonical path resolution, and filesystem trait for SigmaOS

## Features

- **MountTable**: mount/unmount with duplicate detection
- **Longest-prefix resolve**: `/home` mount shadows `/` for its subtree
- **normalize()**: canonical absolute paths, rejects relative input
- **Readonly mounts**: per-mount flag surfaced through resolution
- **Typed errors**: `VfsError::{MountPointInUse, NotMounted, InvalidPath, Fs}`

## Usage

```rust
use sigmaos_vfs::MountTable;

let mut mt = MountTable::new();
mt.mount("/", "sigmafs", false)?;
mt.mount("/home", "ext4", true)?;
let (mount, rel) = mt.resolve("/home/user/file")?;
```

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Memory Manager](../SigmaOS-memory-manager/Home.md)
- [Registry entry](../Component-SigmaOS-vfs)
- [Full component guide](../SigmaOS-vfs)
- [SigmaOS Home](../Home)

