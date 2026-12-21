# SigmaOS Future Component Plan

Future components are planned based on other Linux/BSD distributions. (GitHub repo-creation quota has since recovered — the blocker now is implementation, not quota.)

## Identified Missing Components

Based on comparison with Arch, Debian, Mint, openSUSE Slowroll, RHEL, Rocky Linux, and Ubuntu:

### Locale and Timezone Management
- **Current Status**: Planned — repository not yet created (not yet in `COMPONENTS.toml`)
- **Inspiration**: Debian `locale-gen`, Arch `localectl`, Ubuntu `timedatectl`
- **Plan**: Add locale management to existing SigmaOS-scheduler or SigmaOS-shell components
- **Alternative**: Use systemd-localed integration

### Disk Management
- **Current Status**: Planned — declared in `COMPONENTS.toml`, repository pending publication
- **Inspiration**: Arch `fdisk`, `parted`, `lsblk`, Debian `parted`, RHEL `blivet`
- **Plan**: Enhance existing SigmaOS-VFS or SigmaOS-storage components
- **Alternative**: Use existing storage management in SigmaOS-ISO installer

### Package Manager Backend
- **Current Status**: SigmaOS-pacman already exists
- **Enhancement**: Add more advanced dependency resolution
- **Inspiration**: Arch `pacman`, Debian `apt`, openSUSE `zypper`

### Systemd Integration
- **Current Status**: SigmaOS-init-systemd already exists
- **Enhancement**: Add more service management capabilities
- **Inspiration**: systemd unit management across all distros

### Filesystem Tools
- **Current Status**: SigmaOS-btrfs-subvols, SigmaOS-zfs exist
- **Enhancement**: Add ext4/xfs support
- **Inspiration**: Arch filesystem tools, Debian filesystem utilities

### Network Configuration
- **Current Status**: SigmaOS-network-manager, SigmaOS-wifi exist
- **Enhancement**: Add more network configuration options
- **Inspiration**: NetworkManager, systemd-networkd, Netplan

### Bootloader Management
- **Current Status**: SigmaOS-boot-manager, SigmaOS-sigma-bootloader exist
- **Enhancement**: Add GRUB/systemd-boot improvements
- **Inspiration**: Arch grub-mkconfig, Debian update-grub

### Container Support
- **Current Status**: Docker, Podman support in SigmaOS-app-env
- **Enhancement**: Add container orchestration
- **Inspiration**: Docker Compose, Podman compose

### Security Hardening
- **Current Status**: SigmaOS-security-hardening, SigmaOS-pf-firewall exist
- **Enhancement**: Add SELinux/AppArmor profiles
- **Inspiration**: RHEL SELinux, Ubuntu AppArmor

## Implementation Strategy

1. **Enhance existing components** rather than creating new repos
2. **Add features to SigmaOS-ISO** that can be extracted later
3. **Use SigmaOS-main connector registry** for component coordination
4. **Document temporary implementations** in Wiki staging
5. **Plan dedicated repositories** once implementations are ready to publish

## Repository Creation

GitHub repo-creation quota has recovered; remaining steps when an implementation is ready:
1. Create the dedicated repository (`SigmaOS-*` naming, public, GPL-3.0-or-later)
2. Migrate the implementation out of staging/consolidated suites
3. Update interconnections (`COMPONENTS.toml`, `depends_on`) and Wiki pages
4. Push to GitHub with proper commit messages

## Priority Order

1. SigmaOS-locale (locale/timezone management)
2. SigmaOS-disk (disk/partition management)
3. Enhanced systemd integration
4. Extended filesystem support
5. Advanced network configuration
6. Container orchestration
7. Security profiles (SELinux/AppArmor)
