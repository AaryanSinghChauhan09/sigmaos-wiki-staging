# SigmaOS Allocators

Low-level memory allocation primitives for SigmaOS: buddy frame allocator and slab cache.

## Overview

SigmaOS-allocators provides the physical-memory and kernel-object allocation layers that sit below the rest of the system. The buddy allocator manages page frames for large contiguous allocations; the slab allocator provides fast fixed-size object caches.

## Features

- **Buddy frame allocator**: power-of-two block splitting/coalescing for contiguous physical memory
- **Slab allocator**: fixed-size object caches with per-cache free lists
- **No-std compatible**: designed for kernel use alongside the allocator trait surface

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Kernel](../SigmaOS-kernel/Home.md)
- [SigmaOS Memory Manager](../SigmaOS-memory-manager/Home.md)
- [Registry entry](../Component-SigmaOS-allocators)
- [Full component guide](../SigmaOS-allocators)
- [SigmaOS Home](../Home)

