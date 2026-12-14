# SigmaOS Component Inventory

Full inventory of all implemented SigmaOS components. Last updated to reflect Wave 2 (11 improved core components).

## Summary Table

| Component | Language | Status | GitHub |
|---|---|---|---|
| SigmaOS-first-boot | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-first-boot) |
| SigmaOS-repo | Bash | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-repo) |
| SigmaOS-ISO | Bash/Makefile | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) |
| SigmaOS-mirror | Bash/Python | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-mirror) |
| SigmaOS-config-system | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-config-system) |
| SigmaOS-update-system | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-update-system) |
| SigmaOS-arch-system-optimizer | Bash | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-arch-system-optimizer) |
| SigmaOS-build-system | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-build-system) |
| SigmaOS-devscripts | Bash/Python | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-devscripts) |
| SigmaOS-kernel | Makefile/Bash | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel) |
| SigmaOS-desktop | Bash/TOML | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-desktop) |
| SigmaOS-config-system (earlier) | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-config-system) |
| SigmaOS-build-system (earlier) | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-build-system) |
| SigmaOS-update-system (earlier) | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-update-system) |
| SigmaOS-recovery-system | Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-recovery-system) |
| SigmaOS-security-hardening | Bash/Rust | ✅ Implemented | [link](https://github.com/AaryanSinghChauhan09/SigmaOS-security-hardening) |

---

## Wave 2 Core Components (11 Improved)

### SigmaOS-first-boot

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-first-boot
- **Description**: First-run wizard that configures locale, keyboard layout, timezone, user account, and desktop theme on initial boot. Implements a `Plan` / `Step` execution model with `--defaults`, `--print-plan`, and `--no-apply` flags.
- **Language**: Rust (edition 2021, GPL-3.0-or-later)
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-config-system (writes initial config), SigmaOS-desktop (applies theme)
  - `consumed_by`: SigmaOS-ISO (bundled in live environment), SigmaOS-installer

### SigmaOS-repo

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-repo
- **Description**: Manages the SigmaOS pacman package repository: validates `.pkg.tar.*` signatures, deduplicates unchanged packages, runs `repo-add`, and materializes symlinks for static hosting on `stable` and `unstable` branches.
- **Language**: Bash
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-build-system (consumes built packages), SigmaOS-devscripts (CI helpers)
  - `consumed_by`: SigmaOS-mirror (mirrors the produced repo), SigmaOS-update-system (reads package database)

### SigmaOS-ISO

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-ISO
- **Description**: Live ISO build pipeline. Produces BIOS and UEFI bootable images with split `.part` assets, a `scripts/reassemble-iso.sh` helper, and optional Secure Boot signing. Hosts the rolling release on GitHub Releases.
- **Language**: Bash / Makefile
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-first-boot (bundled), SigmaOS-kernel (custom kernel), SigmaOS-desktop (desktop layer), SigmaOS-repo (package source)
  - `consumed_by`: end users (download and boot)

### SigmaOS-mirror

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-mirror
- **Description**: Mirror management for SigmaOS package servers. Generates and ranks mirrorlists, synchronizes repo trees, and provides scripts for mirror operators.
- **Language**: Bash / Python
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-repo (source repository to mirror)
  - `consumed_by`: SigmaOS-update-system (selects fastest mirror), installed systems (pacman mirrorlist)

### SigmaOS-config-system

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-config-system
- **Description**: Declarative configuration management with TOML, JSON, and YAML support, schema validation, and hot-reloading of changed config files.
- **Language**: Rust
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: (none — base layer)
  - `consumed_by`: SigmaOS-first-boot, SigmaOS-update-system, SigmaOS-desktop, SigmaOS-build-system

### SigmaOS-update-system

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-update-system
- **Description**: Rolling release update manager. Checks update channels (stable / unstable), notifies the user, applies updates via pacman, and provides safe rollback to the previous state.
- **Language**: Rust
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-mirror (selects mirror), SigmaOS-config-system (channel config), SigmaOS-repo (package database)
  - `consumed_by`: SigmaOS-desktop (tray notifications), installed systems (`sigmaos-update` command)

### SigmaOS-arch-system-optimizer

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-arch-system-optimizer
- **Description**: Post-install Arch Linux tuning: applies kernel sysctl parameters, selects the optimal I/O scheduler per storage class, enables and hardens systemd services, and configures CPU governor for desktop workloads.
- **Language**: Bash
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-kernel (expects SigmaOS kernel for full parameter set)
  - `consumed_by`: SigmaOS-ISO (run during first boot), SigmaOS-first-boot (invoked from setup plan)

### SigmaOS-build-system

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-build-system
- **Description**: Reproducible build system that generates `.pkg.tar.zst` (and other formats), verifies build outputs, and supports incremental rebuilds. Inspired by Debian's `dpkg-buildpackage` / `sbuild` workflow.
- **Language**: Rust
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-config-system (build manifest), SigmaOS-devscripts (lint/format helpers)
  - `consumed_by`: SigmaOS-repo (consumes packages), SigmaOS-devscripts (CI pipeline)

### SigmaOS-devscripts

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-devscripts
- **Description**: Collection of developer scripts for building, linting, formatting, and releasing SigmaOS components. Analogous to Debian's `devscripts` package — wraps common tasks behind consistent entry points.
- **Language**: Bash / Python
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-build-system (triggers builds), SigmaOS-repo (triggers repo-update)
  - `consumed_by`: CI workflows across all SigmaOS component repositories

### SigmaOS-kernel

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-kernel
- **Description**: Custom kernel configuration and packaging. Applies SigmaOS-specific patches (scheduler tuning, latency improvements), builds and signs the kernel, and produces a pacman package for distribution.
- **Language**: Makefile / Bash
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: upstream Linux kernel source
  - `consumed_by`: SigmaOS-ISO (bundled in image), SigmaOS-arch-system-optimizer (kernel parameters), installed systems

### SigmaOS-desktop

- **GitHub**: https://github.com/AaryanSinghChauhan09/SigmaOS-desktop
- **Description**: Hyprland/Wayland desktop meta-package. Configures the Wayland compositor, status bar (Waybar), notification daemon, application launcher (Wofi), and default keybindings and themes.
- **Language**: Bash / TOML
- **Status**: ✅ Implemented
- **Cross-references**:
  - `consumes`: SigmaOS-config-system (desktop config), SigmaOS-first-boot (initial theme), SigmaOS-kernel (Wayland-capable kernel)
  - `consumed_by`: SigmaOS-ISO (desktop session), SigmaOS-update-system (tray integration), end users

---

## Previously Implemented Components (Phase 1 / Earlier Wave)

| Component | Description | Status |
|---|---|---|
| SigmaOS-recovery-system | System snapshots and rollback | ✅ Implemented |
| SigmaOS-security-hardening | AppArmor, SELinux, firewall, and audit | ✅ Implemented |

---

## Wiki-Only Components (140+)

These components have staged Wiki pages in this repository. GitHub repositories are being created as rate limits allow.

Refer to README.md for the full categorized list covering Development Tools, Language Runtimes, Virtualization, Networking, App Environment, DOS/Legacy, Database, Data Science, Meta-Components, Tools, Creative Tools, Office Suite, and Gaming.
