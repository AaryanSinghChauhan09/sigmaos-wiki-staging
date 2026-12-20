# SigmaOS Scheduler

CPU scheduling implementation for SigmaOS, inspired by Linux kernel CFS/EEVDF design.

## Overview

SigmaOS-scheduler implements the runqueue and scheduling-policy layer: task selection, priority/vruntime accounting, and the interfaces the kernel uses to pick the next runnable task.

## Features

- **Runqueue model**: per-CPU ready queues with O(log n) selection
- **CFS/EEVDF-style accounting**: virtual-runtime based fair scheduling
- **Kernel integration surface**: the API `SigmaOS-kernel` calls for context switches

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Kernel](../SigmaOS-kernel/Home.md)
- [Registry entry](../Component-SigmaOS-scheduler)
- [Full component guide](../SigmaOS-scheduler)
- [SigmaOS Home](../Home)

