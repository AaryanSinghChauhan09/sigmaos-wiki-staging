# SigmaOS Hardware Support Matrix

Honest, evidence-based hardware status. "Verified" means exercised in CI
(QEMU/OVMF) or on real hardware; "untested" means the code path exists but
has no repeatable evidence yet. Last updated 2026-12-01.

## Verified in CI (QEMU / OVMF)

| Area | Status | Evidence |
|---|---|---|
| Boot (BIOS + UEFI) | ✅ Verified | `build-iso` firmware boot test, `sigmaos-rolling` 2026.12.01 |
| Secure Boot | ✅ Signed | ISO signed with `SigmaOS-SecureBoot-CA.crt`; `secureboot-e2e` workflow |
| Storage (virtio-blk) | ✅ Verified | installer-e2e installs to `/dev/vda`, Btrfs root confirmed |
| Network (virtio-net, user NAT) | ✅ Verified | QEMU `-netdev user` in all boot tests |
| Serial console | ✅ Verified | installer-e2e drives installs over ttyS0 |
| Installer (partition → format → pacstrap → bootloader → first boot) | ✅ In CI | `qemu_installer_e2e.sh` Phase A+B |
| Snapshots / rollback | ✅ In CI | Phase C: snapshot → mutate → rollback → verify |

## Package-level support (installed, not hardware-verified)

| Area | Packages shipped | Status |
|---|---|---|
| Graphics | mesa, vulkan-icd-loader, lib32-mesa | ⚠️ Untested on real GPU |
| Wi-Fi | iwd, wpa-supplicant component, NetworkManager | ⚠️ Untested on real Wi-Fi hardware |
| Bluetooth | bluez, obex | ⚠️ Untested |
| Audio | pipewire, pipewire-pulse/alsa/jack, wireplumber, pavucontrol | ⚠️ Untested on real audio hardware |
| Display scaling | hyprland/kanshi configs | ⚠️ Untested multi-monitor/HiDPI |
| Suspend/resume | systemd-logind, upower, power-profiles-daemon | ⚠️ Untested on real hardware |
| Firmware updates | fwupd (package list) | ⚠️ Untested |
| Kernel fallback | linux, linux-lts, linux-zen, linux-hardened choices in installer | ✅ Selectable at install |

## Known limitations

- No physical-hardware test fleet yet — the matrix above is the tracking
  document; rows move to "Verified" only with logged test evidence.
- `SigmaOS-kernel` (monolithic research kernel) does not compile on
  15 GB hosts — the shipping kernel is Arch `linux`.
- LUKS encryption path exists (`sigmaos-luks`) but encrypted-install e2e
  is not yet automated.

## How to contribute hardware reports

Boot the `sigmaos-rolling` ISO on your machine and record: GPU
(`lspci | grep -i vga`), Wi-Fi chipset, audio device, suspend behavior.
Open an issue on `SigmaOS-ISO` with the `hardware` label.
