# SigmaOS Live USB Builder

Live USB image creation and device flashing for SigmaOS.

## Overview

SigmaOS Live USB Builder manages bootable image sources and flash jobs for writing SigmaOS live images to USB and SD devices. It enforces safe-target rules: mounted devices and internal NVMe/system disks are refused.

## Features

- **Image sources**: ISO/IMG/RAW images with labels, size checks, verification marks
- **Safe targets**: Rejects mounted devices, non-`/dev/` paths, NVMe internals, zero-size devices
- **Flash jobs**: Idle → Writing → Syncing → Done / Failed state machine with byte progress
- **Capacity check**: Image must fit on target device
- **Persistence**: Jobs saved to `$XDG_STATE_HOME/sigmaos/live-usb-builder/`
- **CLI**: `verify`, `list`

## Usage

```bash
sigmaos-live-usb-builder verify ~/downloads/sigmaos.iso
sigmaos-live-usb-builder list
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [Registry entry](../Component-SigmaOS-live-usb-builder)
- [Full component guide](../SigmaOS-live-usb-builder)
- [SigmaOS Home](../Home)

