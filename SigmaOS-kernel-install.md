# SigmaOS-kernel-install

Kernel + initramfs installer — `/boot` layout, retention, boot entries.

## Purpose

Plan installation of a kernel image and companion initramfs:
`/boot/vmlinuz-<release>` / `initramfs-<release>.img` naming,
keep-N release retention with stale pruning, and bootloader entry
generation for GRUB, systemd-boot, syslinux, and limine.

## API

- `KernelImage` + `validate_release()` — release string rules
- `Bootloader::parse()` — grub/systemd-boot/syslinux/limine
- `plan_install(boot_dir, kernel, installed, bootloader, keep, args)`
  → `InstallPlan { files, stale, boot_entry }`
- `render_entry()` — per-bootloader entry text

## See Also
- [Registry entry](Component-SigmaOS-kernel-install)

- [SigmaOS-mkinitcpio](SigmaOS-mkinitcpio) — initramfs production
- [SigmaOS-boot-manager](SigmaOS-boot-manager) — boot entry registration
- [SigmaOS-kernel](SigmaOS-kernel) — kernel builds
