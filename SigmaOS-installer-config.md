# SigmaOS-installer-config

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
sigmaos-installer-config init-config sigmaos user

# Add disk
sigmaos-installer-config add-disk /dev/sda / ext4

# Set network
sigmaos-installer-config set-network eth0 dhcp

# Set bootloader
sigmaos-installer-config set-bootloader systemd-boot

# Set desktop
sigmaos-installer-config set-desktop hyprland

# Add package
sigmaos-installer-config add-package vim

# Set locale
sigmaos-installer-config set-locale en_US.UTF-8

# Set timezone
sigmaos-installer-config set-timezone UTC

# Show config
sigmaos-installer-config show-config

# Save config
sigmaos-installer-config save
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
- [Registry entry](Component-SigmaOS-installer-config)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-repo-conf](SigmaOS-repo-conf.md)
- [SigmaOS-installer](SigmaOS-installer/Home)
- [SigmaOS-localectl](SigmaOS-localectl.md)
