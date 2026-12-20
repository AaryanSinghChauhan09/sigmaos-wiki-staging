# SigmaOS Memory Manager

Physical frame allocator and memory region management for SigmaOS.

## Overview

SigmaOS Memory Manager implements a free-range-list physical frame allocator: contiguous allocation, region reservation (kernel, initramfs) with overlap detection, and freeing with automatic coalescing. It exposes allocation statistics and fragmentation metrics for the kernel's memory subsystem.

## Features

- **FrameAllocator**: first-fit contiguous frame allocation
- **reserve()**: carve named regions with overlap rejection
- **free_frames_at()**: free with sorted-insert coalescing
- **Statistics**: free frames/bytes, free range count (fragmentation)
- **FRAME_SIZE**: 4096-byte frames

## Usage

```rust
use sigmaos_memory_manager::FrameAllocator;

let mut mm = FrameAllocator::new(1 << 20);
mm.reserve("kernel", 0, 256)?;
let frames = mm.alloc(16)?;
mm.free_frames_at(frames, 16)?;
```

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS VFS](../SigmaOS-vfs/Home.md)
- [Registry entry](../Component-SigmaOS-memory-manager)
- [Full component guide](../SigmaOS-memory-manager)
- [SigmaOS Home](../Home)

