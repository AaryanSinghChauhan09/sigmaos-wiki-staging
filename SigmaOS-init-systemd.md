# SigmaOS-init-systemd

**Category:** System | **Language:** Bash | **License:** GPL-3.0-or-later | **Status:** Stable

## Purpose

systemd init system component for SigmaOS. Provides systemd service units for SigmaOS services.

## Features

- **Service management** — systemd-based service control
- **Snapshot automation** — Scheduled Btrfs snapshot creation
- **Profile management** — System profile application at boot

## Components

- `sigmaos-profile.service` — Profile management service
- `sigmaos-snapshot.service` — Btrfs snapshot service
- `sigmaos-snapshot.timer` — Timer for scheduled snapshots

## See Also
- [Registry entry](Component-SigmaOS-init-systemd)

- [SigmaOS-system-profile](SigmaOS-system-profile) — Declarative configuration
- [SigmaOS-btrfs-subvols](SigmaOS-btrfs-subvols) — Snapshot management
- [SigmaOS-init-openrc](SigmaOS-init-openrc) — Alternative init system
