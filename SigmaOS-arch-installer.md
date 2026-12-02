# SigmaOS-arch-installer

Arch Linux installer configuration and orchestration.

## Description

SigmaOS component for configuring and orchestrating Arch Linux installations. Provides CLI commands to set hostname, username, disk configuration, network settings, bootloader, desktop environment, and package selection.

## Features

- Disk configuration with multiple filesystems (Ext4, Btrfs, Xfs, Reiserfs, F2fs)
- Network configuration (DHCP/static IP)
- Bootloader selection (systemd-boot, GRUB)
- Desktop environment selection (Gnome, Plasma, Xfce, i3, Hyprland)
- Package selection
- Locale and timezone configuration
- Auto-persists state after every mutating command — each CLI invocation is independent
- Strict input validation: unknown filesystem, bootloader, desktop, or network type fails with an error listing valid choices (no silent defaults)
- Mutating commands before `init-config` fail fast with a clear error
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-installer.json` — written atomically (temp file + rename) with owner-only `0600` permissions

## Usage

```bash
# Initialize config
sigmaos-arch-installer init-config sigmaos user

# Add disk
sigmaos-arch-installer add-disk /dev/sda / ext4

# Set network
sigmaos-arch-installer set-network eth0 dhcp

# Set bootloader
sigmaos-arch-installer set-bootloader systemd-boot

# Set desktop
sigmaos-arch-installer set-desktop hyprland

# Add package
sigmaos-arch-installer add-package vim

# Set locale
sigmaos-arch-installer set-locale en_US.UTF-8

# Set timezone
sigmaos-arch-installer set-timezone UTC

# Show config
sigmaos-arch-installer show-config

# Save config
sigmaos-arch-installer save
```

## Commands

- `init-config <hostname> <username>` - Initialize installation configuration
- `add-disk <device> <mount> <fs>` - Add a disk configuration
- `set-network <interface> <type>` - Set network configuration
- `set-bootloader <bootloader>` - Set bootloader (systemd-boot, grub, none)
- `set-desktop <desktop>` - Set desktop environment (gnome, plasma, xfce, i3, hyprland, none)
- `add-package <package>` - Add a package to install
- `set-locale <locale>` - Set system locale
- `set-timezone <timezone>` - Set system timezone
- `show-config` - Display current configuration
- `save` - Save configuration to state file
- `load` - Load configuration from state file
- `path` - Show state file path

## Configuration

The component stores its state in `$XDG_STATE_HOME/sigmaos/arch-installer.json` (typically `~/.local/state/sigmaos/arch-installer.json`). This can be overridden with the `SIGMAOS_ARCH_INSTALLER_FILE` environment variable.

## Filesystem Types

- `ext4` - Standard Linux filesystem
- `btrfs` - Copy-on-write filesystem with snapshots
- `xfs` - High-performance filesystem
- `reiserfs` - Journaled filesystem
- `f2fs` - Flash-friendly filesystem

## See Also

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-arch-repo-add](SigmaOS-arch-repo-add.md)
- [SigmaOS-installer](SigmaOS-installer.md)
- [SigmaOS-localectl](SigmaOS-localectl.md)
