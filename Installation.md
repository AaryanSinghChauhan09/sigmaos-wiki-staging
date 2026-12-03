# Installation

SigmaOS installs from the live ISO using `sigmaos-install` — a defensive
installer that defaults to dry-run and requires explicit destructive flags.

## From the live ISO

1. Boot the SigmaOS ISO (UEFI or BIOS).
2. Open a terminal and run:

   ```sh
   sigmaos-install
   ```

3. Answer the prompts (or pre-seed with environment variables for
   automation/e2e).

## Safety model

- **Default is dry-run**: prints the full plan, writes nothing.
- A real install requires **both** `--destructive` and
  `--confirm-disk <DEV>` matching the target device.
- The installer refuses the disk hosting the running system and any disk
  with mounted partitions.

```sh
sudo sigmaos-install --destructive --confirm-disk /dev/sda /dev/sda
```

## Component selection

| Variable | Values | Default |
|----------|--------|---------|
| `SIGMAOS_SESSION` | `hyprland` `sway` `i3` `plasma` | `hyprland` |
| `SIGMAOS_BOOTLOADER` | `grub` `systemd-boot` | `grub` |
| `SIGMAOS_KERNEL` | `linux` `linux-lts` `linux-zen` `linux-hardened` | `linux` |
| `SIGMAOS_SHELL` | `bash` `zsh` `fish` | `bash` |
| `SIGMAOS_THEME` | `tokyo-night` `catppuccin` `gruvbox` | `tokyo-night` |
| `SIGMAOS_DM` | `none` (tty autologin) `sddm` | `none` |
| `SIGMAOS_ENCRYPT` | `none` `luks` | `none` |
| `SIGMAOS_LOCALE` | e.g. `en_US.UTF-8` | `en_US.UTF-8` |
| `SIGMAOS_KEYMAP` | e.g. `us` | `us` |
| `SIGMAOS_TIMEZONE` | e.g. `UTC` | `UTC` |
| `SIGMAOS_LUKS_PASSPHRASE` | passphrase for LUKS | prompted |
| `SIGMAOS_NONINTERACTIVE` | `1` skips menus | unset |

## Disk layout

- `p1`: 1 GiB FAT32 ESP at `/boot`
- `p2`: rest Btrfs at `/` with subvolumes `@`, `@home`, `@snapshots`,
  `@var_log`, `@var_tmp` — snapshots integrate with `sigmaos-snapshot`.

With `SIGMAOS_ENCRYPT=luks`, `p2` becomes a LUKS2 container; the installer
writes `/etc/crypttab` and adds the `encrypt` mkinitcpio hook. The boot
chain asks for the passphrase on every boot.

## After install

- User is created with sudo; tty1 autologin is enabled for console
  sessions without a display manager.
- `sigmaos-update.timer` and `sigmaos-auto-update.timer` are enabled.
- Themes can be switched with `sigmaos-theme <name>` or
  `sigmaos-theme-picker`.
