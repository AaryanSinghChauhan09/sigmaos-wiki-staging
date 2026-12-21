# SigmaOS Future Development Plan

> **Status update (2026-12-21):** this plan has largely landed — every
> component listed below now exists as a `SigmaOS-*` repository (verified
> against `COMPONENTS.toml` maturity). Kept for roadmap context; for
> current gaps see `DISTRO_INSPIRATION_PLAN.md` and `MISSING_COMPONENTS.md`.

This document outlines planned components for SigmaOS based on gaps compared to mature open source operating systems.

## Core System Components (Priority: High)

### VPN Management
- **Component**: SigmaOS-vpn-manager
- **Purpose**: VPN client management (WireGuard, OpenVPN, IPSec)
- **Features**: Profile management, connection status, split tunneling, kill switch
- **Status**: Implemented

### Container Runtime
- **Component**: SigmaOS-container-runtime
- **Purpose**: Container runtime (Docker-compatible)
- **Features**: Container lifecycle, image management, networking, volumes
- **Status**: Implemented

### System Update Manager
- **Component**: SigmaOS-update-manager
- **Purpose**: System package and firmware updates
- **Features**: Update checking, staging, rollback, delta updates
- **Status**: Implemented

### Backup Manager
- **Component**: SigmaOS-backup-manager
- **Purpose**: System backup and restore
- **Features**: Scheduled backups, incremental backups, cloud sync, restore wizard
- **Status**: Implemented

### Disk Encryption Manager
- **Component**: SigmaOS-disk-encryption
- **Purpose**: Full disk encryption management
- **Features**: LUKS integration, key management, recovery, secure boot integration
- **Status**: Implemented

## Hardware Support (Priority: Medium)

### Thermal Manager
- **Component**: SigmaOS-thermal-manager
- **Purpose**: Thermal management and fan control
- **Features**: Temperature monitoring, fan curves, thermal zones
- **Status**: Implemented

### Sensor Manager
- **Component**: SigmaOS-sensor-manager
- **Purpose**: Hardware sensor monitoring
- **Features**: CPU/GPU temps, fan speeds, voltages, power draw
- **Status**: Implemented

### Storage Manager
- **Component**: SigmaOS-storage-manager
- **Purpose**: Storage device and filesystem management
- **Features**: Disk partitioning, RAID, LVM, SMART monitoring
- **Status**: Implemented

### Battery Manager
- **Component**: SigmaOS-battery-manager
- **Purpose**: Battery monitoring and power management
- **Features**: Charge levels, health, power profiles, battery saver
- **Status**: Implemented


## Network Services (Priority: Medium)

### DNS Manager
- **Component**: SigmaOS-dns-manager
- **Purpose**: DNS configuration and caching
- **Features**: DNS server config, caching, DNSSEC, DoH/DoT
- **Status**: Implemented

### Firewall Manager
- **Component**: SigmaOS-firewall-manager
- **Purpose**: Advanced firewall management
- **Features**: Rule management, zones, NAT, port forwarding
- **Status**: Implemented

### Proxy Manager
- **Component**: SigmaOS-proxy-manager
- **Purpose**: Proxy configuration and management
- **Features**: HTTP/SOCKS proxies, PAC files, authentication
- **Status**: Implemented

### Mail Manager
- **Component**: SigmaOS-mail-manager
- **Purpose**: Email client configuration
- **Features**: Account management, SMTP/IMAP/POP3, encryption
- **Status**: Implemented

## Desktop Environment (Priority: Low)

### Theme Manager
- **Component**: SigmaOS-theme-manager
- **Purpose**: Desktop theme management
- **Features**: GTK/Qt themes, icon themes, cursor themes, wallpapers
- **Status**: Implemented

### App Manager
- **Component**: SigmaOS-app-manager
- **Purpose**: Application installation and management
- **Features**: App discovery, installation, updates, removal
- **Status**: Implemented

### Settings Manager
- **Component**: SigmaOS-settings-manager
- **Purpose**: System settings management
- **Features**: GUI settings, configuration profiles, sync
- **Status**: Implemented

### Accessibility Manager
- **Component**: SigmaOS-accessibility-manager
- **Purpose**: Accessibility features
- **Features**: Screen reader, magnifier, keyboard navigation, high contrast
- **Status**: Implemented

## Development Tools (Priority: Low)

### IDE Manager
- **Component**: SigmaOS-ide-manager
- **Purpose**: IDE and editor management
- **Features**: Code editor config, LSP, debugging, version control
- **Status**: Implemented

### Build Manager
- **Component**: SigmaOS-build-manager
- **Purpose**: Build system management
- **Features**: Compiler config, build tools, cross-compilation
- **Status**: Implemented

### Package Builder
- **Component**: SigmaOS-package-builder
- **Purpose**: Package creation and publishing
- **Features**: Package format, signing, repository management
- **Status**: Implemented

## Security (Priority: High)

### Security Scanner
- **Component**: SigmaOS-security-scanner
- **Purpose**: Security vulnerability scanning
- **Features**: CVE checking, malware scanning, integrity verification
- **Status**: Implemented

### Audit Manager
- **Component**: SigmaOS-audit-manager
- **Purpose**: Security audit logging
- **Features**: Event logging, compliance reporting, forensic analysis
- **Status**: Implemented

### Key Manager
- **Component**: SigmaOS-key-manager
- **Purpose**: Encryption key management
- **Features**: Key generation, storage, rotation, hardware security modules
- **Status**: Implemented


## Implementation Timeline

1. **Phase 1 (Immediate)**: VPN manager, container runtime, update manager
2. **Phase 2 (Short-term)**: Backup manager, disk encryption, thermal manager
3. **Phase 3 (Medium-term)**: DNS manager, firewall manager, storage manager
4. **Phase 4 (Long-term)**: Theme manager, app manager, settings manager

## Notes

- All components will follow SigmaOS conventions: Rust implementation, GPL-3.0-or-later, no unsafe code, secure defaults
- Components will be purpose-based repositories with COMPONENT.toml manifests
- Each component will have comprehensive wiki documentation
- Interconnectivity via tools-sigmaos.sh scripts
