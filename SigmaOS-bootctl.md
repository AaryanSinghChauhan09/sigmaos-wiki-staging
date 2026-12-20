# SigmaOS-bootctl

Bootloader entry management for SigmaOS.

## Features

- Bootloader detection (systemd-boot, GRUB, Syslinux)
- Boot entry management (add, remove, list)
- Boot entry metadata (title, kernel, initrd, options, EFI)
- Default boot entry setting
- Status reporting
- JSON persistence at `$XDG_STATE_HOME/sigmaos/bootctl.json`

## CLI

```
sigmaos-bootctl list                      List all boot entries
sigmaos-bootctl status                    Show bootloader status
sigmaos-bootctl add --title <t> --kernel <k> [options]
sigmaos-bootctl remove <name>             Remove boot entry
sigmaos-bootctl default <name>            Set default boot entry
sigmaos-bootctl path                      Show state path
```

## See Also
- [Registry entry](Component-SigmaOS-bootctl)

- [SigmaOS-systemd-boot](SigmaOS-systemd-boot.md)
- [SigmaOS-grub](SigmaOS-grub.md)
- [SigmaOS-ab-boot](SigmaOS-ab-boot.md)
