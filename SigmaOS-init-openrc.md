# SigmaOS-init-openrc

**Category:** System | **Language:** Bash | **License:** GPL-3.0-or-later | **Status:** Stable

## Purpose

OpenRC init system component for SigmaOS. Provides service scripts for SigmaOS services.

## Features

- **Service management** — OpenRC-based service control
- **Snapshot automation** — Scheduled Btrfs snapshot creation
- **Profile management** — System profile application at boot

## Components

- `sigmaos-profile` — Profile management service
- `sigmaos-snapshot` — Btrfs snapshot service

## See Also
- [Registry entry](Component-SigmaOS-init-openrc)

- [SigmaOS-system-profile](SigmaOS-system-profile) — Declarative configuration
- [SigmaOS-btrfs-subvols](SigmaOS-btrfs-subvols) — Snapshot management
