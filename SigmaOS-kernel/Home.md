# SigmaOS Kernel

SigmaOS microkernel core: scheduler, VFS, syscall gate, and memory management.

## Overview

SigmaOS-kernel is the monolithic research kernel crate covering the core OS subsystems — scheduling, virtual memory, filesystem interfaces, and the syscall boundary. It is the reference implementation against which the smaller `SigmaOS-sigma-kernel` research crate is compared.

## Status

- Library tests pass; the full crate is large (~monolithic) and does not compile on hosts with ~15 GB RAM — crate splitting is a known prerequisite before CI can gate it.
- `SigmaOS-sigma-kernel` remains the actively tested research kernel (`cargo test --lib` passes).

## Build & Test

```sh
cargo test --lib   # on constrained hosts
cargo build        # requires more RAM / crate splitting
```

## See Also

- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Sigma-Kernel](../SigmaOS-sigma-kernel/Home.md)
- [SigmaOS Scheduler](../SigmaOS-scheduler/Home.md)
- [SigmaOS Allocators](../SigmaOS-allocators/Home.md)
