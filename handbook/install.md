# Installing SigmaOS

SigmaOS is an Arch-based distribution shipped as a live ISO. The ISO boots
to a working Hyprland session; installation runs from the live environment
using the built-in SigmaOS installer (a guided TUI/dashboard flow). A
Calamares-based installer (`sigmaos-calamares`) is packaged in the SigmaOS
repository and is the planned replacement for a fully graphical install
experience.

## What you need

- A USB stick (4 GB or larger) and another computer to write the image.
- UEFI firmware is recommended; legacy BIOS boot is supported where the
  hardware allows it.
- For NVIDIA or very new hardware, check the [hardware notes](hardware.md)
  first — some GPUs need proprietary drivers selected during install.

## Write the ISO

Download the latest SigmaOS ISO and its `.sig`/checksum file from the
releases page, verify the signature, then write it to the stick:

```sh
# Linux/macOS
sudo dd if=sigmaos-YYYY.MM-x86_64.iso of=/dev/sdX bs=4M status=progress oflag=sync

# or use a GUI writer such as balenaEtcher
```

## Install

1. Boot the USB stick. On UEFI machines pick the UEFI entry; on BIOS-only
   machines pick the non-UEFI entry.
2. The live session starts automatically. Connect to a network if you want
   the installer to fetch the latest package set; offline installs work too.
3. Start the installer from the live session (`sigmaos-iso-install` or the
   install entry in the application menu).
4. Choose your language, keyboard layout, and timezone.
5. Pick a partitioning mode. Guided installation erases the selected disk;
   manual partitioning supports Btrfs and LUKS encryption.
6. Create your user account and hostname, review the summary, and install.
7. Reboot when prompted and remove the USB stick.

The installer sets up the bootloader (Limine on UEFI systems, with GRUB
configs for BIOS paths), enables Btrfs snapshots where the root filesystem
is Btrfs, and configures the SigmaOS package sources.

## After install

- Update everything: `sigmaos-update` (wraps `pacman -Syu` with safety
  checks) or `sudo pacman -Syu`.
- AUR packages: `yay` is preinstalled; `sigmaos-pm` dispatches to the right
  package tool.
- Snapshots: if you installed on Btrfs, `sigmaos-snapshot create` takes a
  snapshot manually; `sigmaos-update` and `sigmaos-security-update` create
  one automatically before changing the system, and `snapper list` /
  `sigmaos-snapshot restore` bring it back.
