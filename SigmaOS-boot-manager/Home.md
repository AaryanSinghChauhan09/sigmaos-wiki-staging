# SigmaOS Boot Manager

- Full component guide: [SigmaOS-boot-manager](../SigmaOS-boot-manager)

Boot manager component for SigmaOS: boot entry discovery, selection, and handoff.

## Overview

SigmaOS-boot-manager handles the pre-OS boot stage: discovering installed kernels and boot entries, presenting or auto-selecting a boot target, and handing control to the kernel with the correct command line and initrd.

## Features

- **Boot entry model**: kernel/initrd/cmdline records per entry
- **Selection policy**: default entry, fallback entry, and timeout-based choice
- **Handoff interface**: prepares the boot parameters consumed by the kernel entry path

## Build & Test

```sh
cargo build && cargo test
```

## See Also

- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Init](../SigmaOS-init/Home.md)
- [SigmaOS Kernel](../SigmaOS-kernel/Home.md)
