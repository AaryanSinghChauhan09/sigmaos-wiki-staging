# SigmaOS-installer-config

- Full component guide: [SigmaOS-installer-config](../SigmaOS-installer-config)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Installation configuration and orchestration for SigmaOS — hostname, user, disk, network, bootloader, desktop environment, and package selection

## Usage
```bash
# Initialize config
sigmaos-installer-config init-config sigmaos user
# Add disk
sigmaos-installer-config add-disk /dev/sda / ext4
# Set network
sigmaos-installer-config set-network eth0 dhcp
# Set bootloader
sigmaos-installer-config set-bootloader systemd-boot
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
