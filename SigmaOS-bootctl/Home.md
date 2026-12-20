# SigmaOS-bootctl

- Full component guide: [SigmaOS-bootctl](../SigmaOS-bootctl)

systemd-boot utility wrapper for SigmaOS.

## Features
- `list` — List boot entries
- `default <entry>` — Set default boot entry
- `timeout <seconds>` — Set boot menu timeout
- `install` — Install systemd-boot to ESP
- `update` — Update bootloader

## Installation
```bash
bootctl
sigmaos-bootctl list
```

## See Also
- [SigmaOS-kernel-generic](../SigmaOS-kernel-generic)
- [SigmaOS-init-systemd](../SigmaOS-init-systemd)
