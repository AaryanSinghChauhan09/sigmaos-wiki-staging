# SigmaOS-lsinitcpio

Initramfs (cpio newc) inspector — companion to SigmaOS-mkinitcpio.

## Purpose

Parse `070701`/`070702` cpio archives produced by mkinitcpio/dracut:
list entries with mode/uid/gid/size, extract regular files, resolve
hardlink/symlink targets, compute per-kind stats, and detect the
`TRAILER!!!` terminator for integrity.

## API

- `CpioArchive::parse(image)` / `parse_crc(image)` — parse newc archives
- `archive.get(name)`, `archive.extract(image, name)` — lookup & bytes
- `archive.listing()` — `ls -l`-style lines; `archive.stats()` — kind counts
- `build_cpio(&[CpioFile])` — writer used by tests and image builders

## See Also
- [Registry entry](Component-SigmaOS-lsinitcpio)

- [SigmaOS-mkinitcpio](SigmaOS-mkinitcpio) — initramfs image builder
- [SigmaOS-ISO](SigmaOS-ISO) — archiso profile wiring
