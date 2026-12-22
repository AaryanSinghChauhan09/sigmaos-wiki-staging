# SigmaOS Driver Framework

Driver registration, compatible-ID device matching, and lifecycle management.

## Overview

Driver registration, compatible-ID device matching, and probe/bind/remove lifecycle for SigmaOS

## Features

- **Driver registry**: register/remove with duplicate detection
- **Compatible matching**: exact plus suffix fallback (`usb,ehci` matches `usb,ehci,rev2`)
- **Best-match selection**: lowest score wins across all registered drivers
- **Lifecycle**: bind/unbind/suspend/remove with one-driver-per-device enforcement
- **Typed errors**: `DriverError::{DuplicateDriver, NotFound, AlreadyBound, ProbeFailed}`

## Usage

```rust
use sigmaos_driver_framework::{Device, Driver, DriverFramework};

let mut fw = DriverFramework::new();
fw.register(Driver::new("nvme", &["pci8086,7d0b"]))?;
let dev = Device { id: "0000:00:1f.0".into(),
                    compatible: vec!["pci8086,7d0b".into()] };
fw.bind("nvme", &dev)?;
```

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [Registry entry](../Component-SigmaOS-driver-framework)
- [Full component guide](../SigmaOS-driver-framework)
- [SigmaOS Home](../Home)

