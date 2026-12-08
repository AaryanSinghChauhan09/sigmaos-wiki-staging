# Coming from Debian/Ubuntu

SigmaOS is Arch-based, so package management and some paths differ. This
page maps the Debian concepts you're used to.

## Package management

| Debian/Ubuntu | SigmaOS (Arch) |
| --- | --- |
| `apt update && apt upgrade` | `sigmaos-update` or `sudo pacman -Syu` |
| `apt install foo` | `sudo pacman -S foo` (or `yay -S foo` for AUR) |
| `apt search foo` | `pacman -Ss foo` / `yay -Ss foo` |
| `apt remove foo` | `sudo pacman -Rns foo` |
| `dpkg -l` | `pacman -Qs` |
| `/etc/apt/sources.list` | `/etc/pacman.conf` + `/etc/pacman.d/mirrorlist` |
| `unattended-upgrades` | `sigmaos-security-update.timer` |
| PPA | AUR (`yay`/`paru`) or the SigmaOS overlay repo |

`sigmaos-pm` is a dispatcher that routes install/update/remove to the
host's package manager, and `sigmaos-apt` provides Debian-style
safe-upgrade defaults for apt-based environments.

## Init and services

Both use systemd. SigmaOS ships systemd units for its components:

```sh
systemctl status sigmaos-security-update.timer
systemctl list-timers | grep sigmaos
```

## Filesystem layout

Mostly identical (`/etc`, `/var`, `/usr`, `~/.config`). SigmaOS defaults
for the Hyprland session live in `~/.config/hypr/`, `~/.config/waybar/`,
etc.; read-only shipped defaults are under `/usr/share/omarchy/`.

## Desktop environment

SigmaOS defaults to Hyprland (tiling Wayland). A traditional stacked
session option is planned; until then, Hyprland's windowed mode
(`Super + mouse drag` / workspace layouts) covers most mouse-driven
workflows.

## Snapshots and rollback

On Btrfs installs, snapshots are taken automatically before system
changes (Snapper). List with `sudo snapper list`, restore with
`sudo snapper rollback`. This is the safety net that
`unattended-upgrades`-style flows rely on.

## Things that just work differently

- **No snap/flatpak by default** — use AUR packages or the SigmaOS repo.
- **Font rendering**: fontconfig defaults are preconfigured; install
  fonts via packages (`noto-fonts`, `ttf-jetbrains-mono-nerd-basic` are
  already present).
- **Printing**: CUPS is installed; add printers via
  `system-config-printer`.
