# SigmaOS-ISO

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS ISO Builder — multi-architecture live ISO image builder with bootloader integration, a live Hyprland session, and the release pipeline. Principles: ZERO-COPY file operations, FAIL-FAST validation, layered design (mechanism vs policy), KISS. This repository produces the downloadable `.iso` and ships the `sigmaos-install` script that turns it into an installed system — with single-select choice of session, bootloader, kernel, display manager, shell, and theme.

## Architecture
- **Language / Runtime:** `rust` library (`installer`, `iso` modules) + `bash` shipped scripts (Tier: `0`, Stability: `active`)
- **Two installers:** a Rust installer library under `installer/`/`src/` and the production `sigmaos-install` bash script shipped in the ISO airootfs (`iso/archiso/airootfs/usr/local/bin/`). The bash script is what runs on the live system and supports the single-select component menus below.

## Design Principles
- **Single Responsibility & Modularity:** Scoped as an independent SigmaOS component repository with explicit contracts.
- **SOLID & Clean Code:** Follows DRY, KISS, YAGNI, defensive programming, and secure defaults.
- **Rolling Release:** Continuously integrated with no static version release tags.
- **Declared Capabilities:** DRY, KISS, SOLID, Arrange-Act-Assert, Pristine-Sources.

## CLI Reference
Library / configuration component (no standalone CLI binary declared; see `src/lib.rs` or repository scripts).

## Configuration
Component metadata is declared in `COMPONENT.toml`:
- `component.name` = `SigmaOS-ISO`
- `component.tier` = `0`
- **Feature flags:** `default`, `std`, `no_std`, `standalone_test`

## Dependencies
Standard SigmaOS runtime environment (no external Rust crate dependencies).

## Testing
Run the Rust test suite and Clippy checks:

```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
```

## sigmaos-install — interactive component selection

The shipped installer (`iso/archiso/airootfs/usr/local/bin/sigmaos-install`)
offers single-select menus on a real VT for each subsystem that has
real package-backed alternatives:

| Subsystem | Options | Notes |
|---|---|---|
| Session / DE + WM + display server | Hyprland (Wayland), Sway (Wayland), i3 (X11), KDE Plasma (Wayland) | each maps to its own package set + config |
| Bootloader | GRUB, systemd-boot | systemd-boot writes ESP fallback loader + entries |
| Kernel | linux, linux-lts, linux-zen, linux-hardened | each maps to its package + `/boot` artifacts + mkinitcpio preset |
| Login / display manager | tty1 autologin, SDDM greeter | console sessions only; Plasma always uses SDDM |
| Login shell / dotfiles | bash, zsh, fish | all shipped in the base package set |
| Color theme | tokyo-night, catppuccin, gruvbox | Hyprland+waybar stylesheet; Sway gets waybar stylesheet |

Each console session (Hyprland/Sway/i3) gets a generated `.bash_profile`
carrying starship, editor/terminal env, and software-rendering fallbacks
(`WLR_RENDERER=pixman`, `LIBGL_ALWAYS_SOFTWARE`, `GALLIUM_DRIVER=llvmpipe`)
so it boots on VMs/llvmpipe the same way the live ISO does. Sway ships a
self-contained config (own bindings, single waybar panel, `gaps
inner/outer`, wallpaper) under `/usr/share/sigmaos/sessions/sway/` —
it deliberately does not include `/etc/sway/config` to avoid a duplicate
status bar. i3 uses its packaged default (i3bar); Plasma launches via
SDDM with no tty autologin. Note: `WLR_DRM_NO_ATOMIC` is intentionally
NOT set for wlroots sessions — it breaks atomic-incapable legacy
modesets on simple DRM drivers like bochs-drm.

Init system (`systemd`) and package manager (`pacman`) are fixed by
design. Serial consoles, pipes, `--dry-run`, and
`SIGMAOS_NONINTERACTIVE=1` never block on menus — they use env overrides
(`SIGMAOS_SESSION`, `SIGMAOS_BOOTLOADER`, `SIGMAOS_KERNEL`, `SIGMAOS_DM`,
`SIGMAOS_SHELL`, `SIGMAOS_THEME`)
or defaults, keeping CI/e2e automation deterministic.

## Live-session compositor auto-selection

The live ISO's `etc/skel/.bash_profile` picks the compositor at boot:

- `/dev/dri/renderD*` present → **Hyprland** (requires an EGL-capable GPU)
- No render node → **Sway** (wlroots pixman renders on any dumb-buffer
  DRM device — bochs, virtio-gpu without virgl, basic VMware/VirtualBox)
- `SIGMAOS_SESSION=hyprland|sway` forces a choice

This exists because Hyprland's Aquamarine backend fails to create an EGL
renderer on GPU-less virtual devices and leaves a black screen despite
modesetting successfully. Sway ships in `packages.x86_64` with a skel
config under `etc/skel/.config/sway/` that reuses the
`/usr/share/sigmaos/sessions/sway/` waybar config and wallpaper.

CI guards this with `scripts/ci/qemu_desktop_render.sh`: it boots the
real firmware path with `bochs-display` (no render node → Sway path),
waits for multi-user, and requires a **non-uniform screendump** —
proving pixels render, not just that systemd reached a target.

## Contributing
See [SigmaOS Development Guidelines](../Development-Guidelines)

## See Also
- [Registry entry](../Component-SigmaOS-ISO)
- [Full component guide](../SigmaOS-ISO)
- [SigmaOS Home](../Home)
