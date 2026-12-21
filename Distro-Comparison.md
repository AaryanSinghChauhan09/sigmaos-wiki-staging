# SigmaOS vs Arch, Omarchy, Debian, and Linux Mint

SigmaOS combines the rolling freshness of Arch, the curated Wayland desktop polish of Omarchy, the stability guarantees of Debian, and the out-of-the-box usability of Linux Mint — while eliminating their single-distro failure modes through **modular component architecture**, **atomic A/B + generation rollback**, and **BSD-inspired security isolation**.

## Feature Matrix

| Capability | SigmaOS | Arch Linux | Omarchy | Debian | Linux Mint |
|---|---|---|---|---|---|
| **Architecture** | **~1,950 modular component repos** | Monolithic PKGBUILD tree | Dotfiles/script overlay on Arch | Monolithic `.deb` archive | Ubuntu/Debian derivative |
| **Memory Safety** | **`#![forbid(unsafe_code)]` Rust core** | C / Bash scripts | Bash / C / QML | C / Shell | C / Python |
| **Atomic Rollback** | **Built-in (`SigmaOS-rollback`, `SigmaOS-generations`, `SigmaOS-atomic-root`, `SigmaOS-zfs-integration`)** | Manual snapshots only | Manual snapshots | None by default | Timeshift (external) |
| **Declarative Config** | **Built-in (`SigmaOS-sys-declare`, `SigmaOS-config-system`, `SigmaOS-system-profile`)** | Imperative | Imperative | Imperative | Imperative |
| **Privilege Reduction** | **Built-in (`SigmaOS-pledge-caps`, `SigmaOS-jails`, `SigmaOS-wayland-portal`)** | Optional / manual | Optional | AppArmor (partial) | AppArmor (partial) |
| **Default-Deny Firewall** | **`SigmaOS-pf-firewall` + `SigmaOS-firewall`** | Disabled by default | Disabled by default | Disabled by default | UFW (opt-in) |
| **Tamper-Evident Audit** | **SHA-256 chained `SigmaOS-audit-log`** | journald | journald | auditd (opt-in) | journald |
| **Container Isolation** | **OCI runtime (`SigmaOS-container-runtime`) + rootless podman** | Podman/Docker (manual) | None | LXC (optional) | None |
| **Hardware Detection** | **`SigmaOS-drivers-detector` + `sigmaos-hw-*` probing** | Manual/mkinitcpio | None | udev rules | Hardware Manager |
| **Display Management** | **`SigmaOS-display-manager` + Hyprland/Deskland configs** | wlr-randr (manual) | Hyprland config file | Xrandr/Wayland | Display Settings GUI |
| **Power Management** | **Profile-based (`SigmaOS-power-manager`)** | TLP (manual) | None | No default | Power Manager |
| **DNS Resolver** | **`SigmaOS-dns-manager` + `SigmaOS-dns-over-tls` + `SigmaOS-dnssec-validation`** | systemd-resolved | systemd-resolved | resolvconf | NetworkManager |
| **Time Sync** | **`SigmaOS-chrony` / `SigmaOS-ntp` NTP implementations** | systemd-timesyncd | systemd-timesyncd | ntpd/timesyncd | systemd-timesyncd |
| **Mirror Sync** | **`SigmaOS-mirror` speed-test + `SigmaOS-reflector` ranking + `sigmaos-reflector`/`sigmaos-checkupdates` in the ISO** | reflector (manual) | Arch mirrors | apt-mirror | apt-mirror |
| **Package Resolution** | **`SigmaOS-pkg-solver` backtracking solver + `SigmaOS-pockets` Debian-style pins** | pacman ALPM | pacman | apt | apt |
| **Release Model** | **Rolling with atomic recovery; Arch + Debian tracks** | Rolling (manual fix on breakage) | Rolling on Arch | Point release (2-yr freeze) | Point release (LTS base) |
| **Desktop & Suites** | **Hyprland/Deskland + BetterOffice, GenOffice, Craft, BI, BigData, ML/DL** | DIY | Hyprland + curated apps | DE choices, older packages | Cinnamon/MATE/XFCE |

## Key Architectural Advantages

1. **Modular Component Fleet**: ~1,950 independently versioned component repos — each with `COMPONENT.toml` contract, `AGENTS.md` agent rules, generated `STATUS.md`/`AI-AGENT-STATUS.md`, and its own test suite — wired together by `tools-sigmaos.sh` interconnect scripts.
2. **True Atomic Recovery**: Updates target the inactive A/B root (`SigmaOS-atomic-root`) and record a new generation (`SigmaOS-generations`) with ZFS snapshot integration (`SigmaOS-zfs-integration`) and EFI boot selection (`SigmaOS-efi-boot`).
3. **Secure by Default**: Processes drop privileges via `SigmaOS-pledge-caps`, run isolated in `SigmaOS-jails`, mediate desktop access via `SigmaOS-wayland-portal`, and traverse a default-deny `SigmaOS-pf-firewall`. Every audit event is SHA-256 chained via `SigmaOS-audit-log`.
4. **Full Native Identity**: Independent SigmaOS tooling (`sigmaos-*` userland commands, `SigmaOS-mint`/`apt`/`pacman`-compatible front-ends, `SigmaOS-pkgs` + `SigmaOS-pkgs-deb` package pipelines) — no wrapped foreign distro package managers.
5. **Two Release Tracks**: the Arch-based rolling track (`SigmaOS-userland`, `SigmaOS-pkgs`) and the Debian trixie track (`SigmaOS-pkgs-deb` reprepro repo, `debootstrap`/`mmdebstrap` installers, verified install→boot e2e in CI).

## Component Coverage by Domain

| Domain | SigmaOS Components | Arch | Debian |
|--------|-------------------|------|--------|
| **Security** | `SigmaOS-pledge-caps`, `SigmaOS-jails`, `SigmaOS-pf-firewall`, `SigmaOS-audit-log`, `SigmaOS-crypto`, `SigmaOS-wayland-portal`, `SigmaOS-sec-audit`, `SigmaOS-security-hardening` | Optional | Partial |
| **Boot** | `SigmaOS-efi-boot`, `SigmaOS-atomic-root`, `SigmaOS-sigma-bootloader`, `SigmaOS-initramfs` | GRUB/systemd-boot | GRUB |
| **Packaging** | `SigmaOS-pkg-core`, `SigmaOS-build-system`, `SigmaOS-mirror`, `SigmaOS-update-system`, `SigmaOS-rollback`, `SigmaOS-generations`, `SigmaOS-pkg-solver`, `SigmaOS-pockets` | pacman | apt/dpkg |
| **System** | `SigmaOS-process-manager`, `SigmaOS-user-manager`, `SigmaOS-network-manager2`, `SigmaOS-chrony`, `SigmaOS-locale-generation`, `SigmaOS-power-manager` | systemd | systemd |
| **Desktop** | `SigmaOS-display-manager`, `SigmaOS-input-manager`-family, `SigmaOS-wayland-portal`, `SigmaOS-screensaver`, `SigmaOS-notifications` | DIY | GNOME/KDE |
| **Storage** | `SigmaOS-zfs-integration`, `SigmaOS-filesystem`, `SigmaOS-atomic-root`, `SigmaOS-recovery-system` | Manual | LVM/mdadm |

## See Also

- [Home](./Home)
- [Architecture](./Architecture)
- [Security](./Security)
- [Rolling-Release](./Rolling-Release)
- [SigmaOS-rollback](./SigmaOS-rollback)
- [SigmaOS-jails](./SigmaOS-jails)
- [SigmaOS-pf-firewall](./SigmaOS-pf-firewall)
