# SigmaOS Scheduler

CPU scheduling implementation for SigmaOS, inspired by Linux kernel CFS/EEVDF design.

## Overview

CPU scheduling implementation for SigmaOS inspired by Linux kernel CFS and EEVDF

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

