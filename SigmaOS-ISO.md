# SigmaOS-ISO

SigmaOS ISO component — builds the bootable live/installer image for the
SigmaOS distribution using archiso profiles.

## What it produces

- Hybrid BIOS+UEFI live ISO (`sigmaos-desktop-<date>-x86_64.iso`)
- Live session: tty1 autologin → Hyprland (GPU present) or Sway (GPU-less)
- `sigmaos-install` graphical/dry-run capable installer on the live image
- Rolling release assets on the `sigmaos-rolling` tag (split `.part` files)

## Key files

- `iso/archiso/profiledef.sh` — archiso profile (packages, bootloader, perms)
- `iso/archiso/packages.x86_64` — package list (~257 packages)
- `iso/archiso/airootfs/` — filesystem overlay baked into the image
  - `etc/skel/.bash_profile` — live-session compositor auto-selection
  - `etc/skel/.config/sway/config` — Sway fallback session config
  - `usr/local/bin/sigmaos-install` — installer entry point
  - `usr/local/bin/sigmaos-update` — post-install updater
- `scripts/ci/` — QEMU validation scripts

## Session auto-selection (live ISO)

`.bash_profile` on tty1 checks for `/dev/dri/renderD*`:

- Render node present → `Hyprland` (needs EGL-capable GPU)
- No render node → `sway` (wlroots pixman renders on any dumb-buffer DRM
  device: bochs, virtio-gpu w/o virgl, basic VMware/VirtualBox)
- `SIGMAOS_SESSION=hyprland|sway` forces a choice

This exists because Hyprland's Aquamarine backend fails to create an EGL
renderer on GPU-less virtual devices and leaves a black screen.

## CI validation (`.github/workflows/build-iso.yml`)

| Test | Script | Proves |
|------|--------|--------|
| ISO profile | profile validation | package list resolves |
| Boot smoke | `qemu_iso_boot.sh` | post-sysinit markers + hang detection |
| Firmware boot | `qemu_firmware_boot.sh` | BIOS + UEFI paths boot |
| Installer dry-run | `qemu_installer_dryrun.sh` | install plan works, disk untouched |
| Desktop render | `qemu_desktop_render.sh` | non-uniform screendump = pixels render |

The desktop render test boots the real firmware path with `bochs-display`
(no render node → exercises the Sway fallback) and requires a non-uniform
frame — catching black-screen compositor failures that boot-marker tests miss.

## Live credentials

- User: `liveuser` — password: `sigmaos` (documented in README)
- `liveuser` is in `wheel`; `sudo` uses the same password.

## License

GPL-3.0-or-later
