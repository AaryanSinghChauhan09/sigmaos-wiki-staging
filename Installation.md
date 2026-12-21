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

## Debian track (preview)

SigmaOS also ships a Debian-derived edition built on Debian **trixie**
via live-build, with a preseeded Debian installer and a signed
`trixie-sigmaos` apt overlay. This track is **preview** — the release
gates in [Remaining Work](./REMAINING_WORK) (installer e2e, overlay
publish, GPG custody) are still open, so treat images as evaluation
builds, not releases.

- Image + build: `SigmaOS-ISO` (`iso/debian-live/`,
  `scripts/build_debian_live.sh`, `debian-live-build.yml`).
- Package overlay: `SigmaOS-pkgs-deb` (reprepro `trixie-sigmaos` +
  `-security` suites).
- Install path: boot the live image → Debian installer (d-i) with the
  shipped preseed → installed system uses `apt`/`dpkg` with the
  `trixie-sigmaos` suite enabled.
- Migration notes for Debian users live in the umbrella wiki:
  `SigmaOS.wiki` → *Coming from Debian* and *Debian edition parity
  checklist*.

## After install

- User is created with sudo; tty1 autologin is enabled for console
  sessions without a display manager.
- `sigmaos-update.timer` and `sigmaos-auto-update.timer` are enabled.
- Themes can be switched with `sigmaos-theme <name>` or
  `sigmaos-theme-picker`.
