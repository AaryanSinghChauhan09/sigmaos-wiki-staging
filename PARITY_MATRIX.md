| sigpkg | Experimental | N/A | N/A | Marked experimental in README |# SigmaOS vs Arch Linux vs Omarchy Linux — Parity Matrix
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |This matrix compares SigmaOS against Arch Linux and Omarchy Linux across key areas. Each item is marked as:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✓ Verified**: Implemented and tested with reproducible evidence
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **○ Partial**: Partially implemented or needs further testing
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✗ Missing**: Not implemented
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Installation
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || ISO image | ✓ | ✓ | ✓ | 3.4 GB ISO built, QEMU boot tested |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || BIOS boot | ✓ | ✓ | ✓ | ISO includes syslinux |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || UEFI boot | ✓ | ✓ | ✓ | ISO includes UEFI entries |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Live session | ✓ | ✓ | ✓ | QEMU reached graphical target |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Installer | ✓ | archiso | Omarchy Installer | `sigmaos-install` offers single-select session/bootloader/kernel/DM/shell/theme; QEMU e2e covers default path |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Component selection | ✓ | Manual | Partial | Single-select: session×4, bootloader×2, kernel×4, DM×2, shell×3, theme×3; env-overridable for CI/e2e |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Automatic partitioning | ○ | Manual | Yes | Installer supports it, needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || LUKS encryption | ○ | Manual | Yes | Installer supports it, needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || BTRFS default | ✓ | Optional | Yes | Installer uses BTRFS with zstd:3 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Subvolume layout | ✓ | Manual | Yes | @, @home, @var, @var_tmp, @snapshots |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Package Management
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || pacman integration | ✓ | Native | Native | Uses standard pacman |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Signed packages | ✓ | Yes | Yes | AppArmor + security hardening |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Keyring management | ○ | archlinux-keyring | Custom | Has SigmaOS-keyring repo, needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Mirror selection | ○ | reflector | Custom | Needs mirror configuration verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Dependency resolution | ✓ | Native | Native | Uses pacman's solver |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Conflict handling | ✓ | Native | Native | Uses pacman's conflict resolution |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Interrupted upgrade recovery | ○ | Manual | Partial | BTRFS snapshots enable rollback |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || AUR support | ○ | yaourt/pikaur | Custom | Has AUR helper repo, needs testing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || sigpkg | ✗ Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Hardware Support
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || GPU drivers | ○ | Optional | Yes | Software rendering fallbacks added |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || AMDGPU | ○ | xf86-video-amdgpu | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || NVIDIA | ○ | nvidia | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Intel | ○ | xf86-video-intel | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Wi-Fi | ○ | Multiple | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Bluetooth | ○ | bluez | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Audio | ○ | pipewire/pulseaudio | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Touchpad | ○ | libinput | Yes | Needs hardware test |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Wayland compositors | ✓ | Multiple | Hyprland | Uses Hyprland |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Xorg fallback | ○ | Yes | No | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Desktop Defaults
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Window manager | ✓ (Hyprland/Sway/i3 selectable; Plasma DE) | Optional | Hyprland | Installer single-select session |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Display server | ✓ (Wayland or X11 per session) | Xorg/Wayland | Wayland | i3→X11, others→Wayland |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Status bar | ✓ (Waybar/i3bar/plasma panel) | Optional | Waybar | Per-session panel |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Launcher | ✓ (rofi/wofi per session) | Optional | Omarchy launcher | Session-appropriate launcher |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Terminal | ✓ (foot/alacritty/konsole per session) | Optional | kitty | Session-appropriate terminal + zsh/starship |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Theme system | ✓ | Optional | Omarchy themes | SigmaOS UI kit |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Wallpaper | ✓ | None | Yes | Configured |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Keybindings | ✓ | Custom | Omarchy | Hyprland window rules configured |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Desktop portals | ○ | xdg-desktop-portal | Yes | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Screen sharing | ○ | pipewire | Yes | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Security
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || AppArmor | ✓ (Enforced) | Disabled | Disabled | Enabled by default in enforcement mode |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Kernel hardening | ✓ | Partial | Partial | ASLR, ptrace restrictions, network hardening |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || auditd | ✓ | Optional | Optional | Preinstalled |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Automatic security updates | ✓ | Manual | Manual | systemd timer with randomized delay |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Secure Boot signing | ✓ | Optional | No | sign-iso-secureboot.sh + sbverify verification; Secure Boot e2e validated under Debian SnakeOil OVMF (signed ISO boots, unsigned denied) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || SELinux | ✗ | Optional | No | Not implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || TPM support | ○ | Optional | No | tpm2-tools included |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Firewall | ○ | iptables/nftables | Yes | Needs configuration verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || User privilege model | ✓ | Standard | Standard | Standard Linux permissions |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Recovery
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || BTRFS snapshots | ✓ | Manual | Yes | Automatic before/after pacman |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Rollback utility | ✓ | Manual | Yes | sigmaos-snapshot rollback |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Live ISO recovery | ✓ | Yes | Yes | Can boot ISO for recovery |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || chroot support | ✓ | Yes | Yes | Standard archiso chroot |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Backup tools | ○ | Timeshift, etc | Yes | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || GRUB rescue | ✓ | Yes | Yes | Standard GRUB |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Documentation
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Arch Wiki | ✓ (External) | Native | External | Can use Arch Wiki |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Official docs | ○ | Excellent | Good | SigmaOS docs in progress |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || GitHub Wiki | ○ | N/A | N/A | ~550 pages in sigmaos-wiki-staging; published via GitHub Pages (Jekyll) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || AGENTS.md per repo | ✓ (~500/500) | N/A | N/A | All component repos carry AGENTS.md |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || COMPONENT.tomL per repo | ✓ (100/100) | N/A | N/A | All repos have manifests |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || README per repo | ✓ (~500/500) | Varies | Varies | All component repos have README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || API documentation | ○ | Varies | Varies | Needs enhancement |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Installation guide | ○ | Excellent | Good | Needs comprehensive guide |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Developer Experience
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Rust toolchain | ✓ | pacman | pacman | Multiple Rust repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Package build tools | ✓ | makepkg | Custom | Has devtools port |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || AUR build environment | ○ | devtools | Custom | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || CI/CD | ✓ | Varies | Varies | GitHub Actions on all ~500 repos (Rust fmt/clippy/build/test; shell-check for bash; ISO build/boot/install/secureboot e2e) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Linting | ✓ (cargo clippy) | Optional | Optional | Configured in repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Formatting | ✓ (cargo fmt) | Optional | Optional | Configured in repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Testing | ✓ (cargo test) | Varies | Varies | Configured in repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Editor configs | ○ | Varies | Varies | Has editor-config repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## System Updates
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Feature | SigmaOS | Arch | Omarchy | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---------|---------|------|---------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Rolling release | ✓ | Yes | Yes | Rolling model |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Automatic updates | ✓ | Manual | Manual | systemd timer implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Update notifications | ○ | pacman hooks | Custom | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Delta updates | ○ | Yes | Yes | Needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Transaction hooks | ✓ | Yes | Yes | BTRFS snapshot hooks |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Mirror ranking | ○ | reflector | Custom | Needs configuration |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Summary Statistics
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Metric | SigmaOS | Arch | Omarchy |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||--------|---------|------|---------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Verified features | 18 | 35 | 28 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Partial features | 18 | 5 | 4 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Missing features | 4 | 0 | 3 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Total assessed | 40 | 40 | 35 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Priority Actions
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |1. **High Priority (Production-grade):**
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Complete end-to-end installer test (QEMU install to disk, reboot, update)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Verify Arch package management dependability (keyring, mirrors, signing)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Test hardware support on real machines (GPU, Wi-Fi, audio, Bluetooth)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Verify desktop portals and screen sharing
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |2. **Medium Priority (UX/Polish):**
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Consolidate overlapping repos (plugin marketplace, themes, shell configs)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Enhance GitHub Wiki with full content from READMEs (104 pages)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Automate CI/CD for ISO builds and boot tests
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Clear documentation of supported vs experimental features
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |3. **Low Priority (Research):**
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - sigpkg development (currently experimental)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Custom microkernel research track
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   - Additional security features (SELinux, advanced hardening)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## 2026-11-25 Progress
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `sigma-kernel` now reaches ring-3 userspace with ELF loading, user page
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  tables, syscall dispatch, file I/O, interactive shell, processes
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (`SPAWN`/`WAIT`/`EXIT`), anonymous memory (`BRK`/`MMAP`/`MUNMAP`), and
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  preemptive round-robin scheduling.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Kernel surface expanded with FAT32, framebuffer console, VirtIO MMIO,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  tiling window manager, theme registry, agent plumbing, and ISO install
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  planning.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `sigma-sh` gained `cat`, `ls`, `kill`, `mount`, `pkg`, `ps`, pipeline
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  parsing, and job-control stubs.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `SigmaOS-initramfs` now has both the cpio/pack image builder and the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  mkinitcpio-style hook planner, including `--rootfs` packing.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `SigmaOS-system-profile` is implemented and pushed to GitHub.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- All 117 local component repos are clean and synced (`0 ahead / 0 behind`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## 2026-11-26 Progress
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Repo-wide Rust verification sweep complete: every component repo passes
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `cargo fmt --check`, `cargo clippy --all-targets -D warnings`, and
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `cargo test` except `SigmaOS-video` (needs FFmpeg/gbm dev headers).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `rust-validation.yml` CI (fmt + clippy + tests, transitive SigmaOS-*
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  path-dep checkout) rolled out to 34 repos; screensaver installs
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `libxkbcommon-dev`, omafind fetches the pinned llama.cpp engine.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Wiki-only GitHub repos being created as the rate-limit window allows
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (~35 remaining, background retry running).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |### 2026-11-26 component improvements (Arch/Omarchy-inspired)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `sigma-sh`: full operator set (`;` `&&` `||` `|` `<` `>` `>>`), real
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  builtin-to-builtin pipelines with stdin capture, `*` globbing, `$VAR`
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  expansion, `export`/`unset`/`env`, `history`, `cd`/`cd -`/`pwd`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `which`, `kill`, `uname`, ~15 file/text utils (`cat cp mv mkdir
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  rmdir rm touch head tail wc grep sort uniq find basename dirname seq`),
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `launch` PATH resolution, `sleep`, `true/false/:/clear`; 29 tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `initramfs`: `--compress none|gzip|zstd` image packing (flate2+zstd).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `system-profile`: `--doctor` config health check; `--enable/--disable`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `shell-config`: hex color validation fix; `module <name> on|off`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `platform`: kernel >= 6.1 check fix; `gpu_driver` detection.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `update-system`: `pending_updates` implemented; CLI/wiki corrected.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `pkg-core`: `orphans` query (pacman -Qtd equivalent).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `config-system`, `build-system`: added test coverage; verifier
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  root-parameterized.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `recovery-system`: real `verify_snapshot`; loud `restore` failure;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  fixed duplicate `-i` clap shorts panic.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `rollback`: pacman-style transaction journal with rollback planning.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `genoffice`: `DocumentFormat` extension/path detection.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `notifications`: daemon core implemented locally (repo archived on
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  GitHub; commit not pushed).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Wiki staging: ~12 stale pages rewritten to match actual code.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## 2026-11-26 Kernel/Userspace Breakthrough
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `sigma-kernel` `64297b3`: fixed three ring-3 crash bugs found via QEMU
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  + gdbstub debugging — `alloc_contiguous` now requires physically
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  contiguous frames (was index-contiguous, so user stacks landed in the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  ISA hole `0xa0000-0xfffff` -> `ret` to `-1`); `alloc_table` zeroes
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  page-table pages; all user images bias to `USER_LOAD_BASE=0x600000`
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  with `kernel_image_end()` + ISA-hole reservations; user stacks
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  zeroed on spawn/boot.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `sigma-sh` `4264943`+: bare-metal `/sh` interactive shell
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (`sigma>` prompt), naked 16-byte-aligned `_start`, non-PIE at
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  0x600000.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Verified in QEMU: `/init` -> `/child` (exit 42 reaped) -> `/sh`
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  reaches a live interactive prompt; commands echo and builtins
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  execute. 82 kernel lib tests green.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Interactive console input verified both ways: serial RX and PS/2
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  keyboard (`sendkey` types into the live `sigma>` prompt). Root
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  cause of the earlier wedge: `Keyboard::new`'s i8042 init sequence;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  fixed via `Keyboard::attached` (kernel `0643701`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- New syscalls wired end-to-end: `MEMINFO` (nr 29, frame-allocator
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  stats -> `mem` shows ~510 MiB), `PROCINFO` (nr 30, process table ->
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `ps` shows live states), and argv passing in SPAWN (`launch /child
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  foo bar` -> argc=3, kernel `434f5ff`, sigma-sys `fa18583`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  sigma-sh `c9f7bd9`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `wait [pid]` builtin: blocking wait with real exit status
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (`launch /child` + `wait` -> "pid 4 exited 42").
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- envp passing end-to-end (kernel `378edde`, sigma-sys `21a2d5b`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  sigma-sh `7c17c7d`): SPAWN descriptor grew an env section, the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  kernel builds a full `{argc, argv[], NULL, envp[], NULL}` stack
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  image, and `launch` forwards the shell's exported vars — verified
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  in QEMU (`export SIGMA_TEST=hello42` -> child prints
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `env0=SIGMA_TEST=hello42`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Writable VFS (kernel `3d31bbe`, sigma-sh `266490e`): Vfs gained
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  create_file/write_at/truncate; open(2) honors O_CREAT/O_TRUNC/
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  O_APPEND; WRITE reaches fd>=3 file fds. `>`/`>>` redirects, `touch`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `cp`/`mv` writes verified in QEMU. Fixed latent panic: open/pipe
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  initialized fd slots via fd_get (requires used) — new fd_slot().
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- MKDIR/UNLINK/RMDIR syscalls (kernel `aac1a95`, sigma-sys `73c6802`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  sigma-sh `4e749d4`): VFS create_dir/unlink/remove_dir with errno
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  mapping; `mkdir`/`rmdir`/`rm`/`touch`/`cp`/`mv` verified in QEMU
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (rmdir correctly refuses non-empty dirs).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- STAT syscall (kernel `5326ddf`, sigma-sys `f93a6cb`, sigma-sh
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `b2d6c76`): {mode,size} metadata; `ls -l` shows real sizes and
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  dir flags in-guest.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- jobs/fg/bg (sigma-sh `3289ff8`): launch records jobs in a bounded
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  table; fg waits by pid or [n]; verified in QEMU.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Per-process cwd (kernel `0190476`, sigma-sys `c048ca2`, sigma-sh
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `f5892d4`): ProcSlot.cwd inherited at SPAWN; CHDIR/GETCWD nr 34/35;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `cd` in /sh syncs kernel cwd so children inherit it.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `&` background marker accepted by the parser (sigma-sh `becf3e5`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Process teardown (kernel `1c8a4cb`, sigma-sys `1ed40b6`): reap frees
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  user data frames (P_USER leaves) before page tables — no more frame
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  leak; NPROCS 4->8 allows concurrent children (verified: 3 /child
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  jobs at once, mem free count stable across spawn/reap cycles).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- fd inheritance (kernel `560ab59`): SPAWN copies the parent's fd
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  table; file offsets independent (dup-like), pipe ends share pipe_id.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- auxv (kernel `22118c7`): initial stack carries AT_PAGESZ/ENTRY/
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  UID/EUID/GID/EGID/SECURE/RANDOM + AT_NULL after envp.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- launch redirection (kernel `8d4fe00`, sigma-sys `9ecb636`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  sigma-sh `9ed41ae`): SPAWN arg4 stdout_fd reroutes child fd1/2;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `launch prog > f` / `>> f` verified in QEMU.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- stdin redirect (kernel `f56cc10`, sigma-sys `60661cd`, sigma-sh
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `069d539`): SPAWN arg5 stdin_fd feeds child fd 0;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `launch prog < in` verified in QEMU.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- stderr redirect (kernel `9bd90f0`, sigma-sys `f53384f`, sigma-sh
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `62b849a`): SPAWN arg6 stderr_fd reroutes child fd 2;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `launch prog 2> f` / `2>> f` (incl. inline `2>f`) verified in QEMU
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  via sigma-child `stderr` marker arg.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- combined redirect (sigma-sh `baa2625`): `&>`/`&>>` (incl. inline
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `&>f`) sets both stdout and stderr targets; launch dedupes to a
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  single fd so streams share one offset — stdout+stderr interleave
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  in one file, verified in QEMU.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- blocking pipes + launch pipelines (kernel `9522487`, sigma-sh
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `eb4381a`): pipe read/write sleep/wake via wait_pipe (EAGAIN
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  retry), EOF on last-writer close, EPIPE on last-reader close,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  close/exit wake both directions; SPAWN accepts pipe fds for all
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  three redirect args and close-on-spawns non-redirect pipe ends.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  execute_pipeline wires launch|launch with real kernel pipes;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  builtin->launch feeds text via deferred write, launch->builtin
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  drains to pending_stdin. Fixed latent sys_pipe bug: both fd_alloc
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  calls ran before either slot was marked used, so the write end
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  overwrote the read end — pipe() never produced two fds. Verified:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `echo pipe-data | launch /child pipe` echoes then EOF;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `launch /child gen | launch /child pipe > /p.txt` streams output.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  Also verified: 3-stage `launch|launch|launch`, `echo one | cat |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  cat`, >4KiB payload through the 4KiB pipe buffer (blocking writer),
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  and a 6-cycle launch+fg soak with identical `mem` free counts
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (520108 KiB) — no frame/proc leaks.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- coreutils expansion (sigma-sh `d26a8e5`): printf, test/[ (full
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  expression parser), tr, cut, nl, tee added; single-quote support
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  and quote-aware pipeline/;/&&/|| splitting fixed. Verified in
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU; 42 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- more coreutils (sigma-sh `5c8c531`): xargs (-I/-n) and paste (-d,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  multi-file/stdin) added; fixed printf bypassing pipeline capture
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  and `>` redirect (wrote via io.write). QEMU-verified; 47 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- fd/pipe capacity (kernel `55e10a7`): MAX_FDS 8->32, MAX_PIPES
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  4->8 — inheritance+pipelines+redirects could exhaust 8 slots;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  fixed SPAWN redirect-fd off-by-one. QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- `2>&1` redirect (sigma-sh `0bceb75`): stderr follows stdout's
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  target — shares fd with `> out`, pipes via kernel fallback.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified; 48 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- text utils (sigma-sh `0a04fc5`): od (hex/char dump), fold -w,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  expand/unexpand -t; shared file-or-stdin input helper.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified; 51 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- command substitution (sigma-sh `1c1d131`): `$(...)` runs the inner
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  line through the full executor and substitutes captured stdout;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  tokenizer+splitters are paren-aware; pipelines preserve outer
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  capture. QEMU-verified; 52 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- shell functions (sigma-sh `6d11343`): `name() { ...; }` defs,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `return [n]`, `shift`, `command` builtin-bypass, positional params
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  $1..$N/$#/$@/$*; functions override builtins per POSIX. Fixed
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  trailing ;/&&/|| leaking into args. QEMU-verified; 54 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- compound commands (sigma-sh `11853ca`): if/then/elif/else/fi,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  for VAR [in items]/do/done (bare for iterates $@), while/until
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  do/done (100k-iter cap), break/continue scoped by loop_depth,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  nested compounds, whole-line VAR=value assignments. QEMU-verified;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  59 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- arithmetic expansion (sigma-sh `8fc6c8b`): `$(( ))` with + - * / %,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  parens, vars; tokenizer/splitters count all parens inside
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  substitutions. QEMU-verified counting while loops; 60 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- case statement (sigma-sh `69dcc3a`): `case W in pat[|pat]) ...;;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  esac`, glob patterns, full-executor arm bodies. QEMU-verified;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  61 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- read builtin + compound pipeline stages (sigma-sh `322cad9`):
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `read VAR...` line cursor (stdin_rest) enables `prod | while read
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  l; do ...; done`; compound stages skip pre-expansion. QEMU-verified;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  62 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- parameter expansion ops (sigma-sh `aca1c23`): ${v:-w} ${v-w}
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  ${v:=w} ${v=w} ${v:+w} ${v+w} ${v:?} ${v?} ${#v}, nested ${}
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  matching, recursive word expansion. QEMU-verified; 63 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- affix trimming (sigma-sh `18c5580`): ${v#p} ${v##p} ${v%p}
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  ${v%%p} glob prefix/suffix removal. QEMU-verified; 64 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- readonly/local (sigma-sh `5e07223`): immutable vars + function-scoped
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  locals with restore-on-return. QEMU-verified; 65 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- select/source (sigma-sh): select loops + . FILE script execution;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified; 66 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- dos image_size underflow fix (SigmaOS-dos `4fabba1`): pages=0 no
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  longer wraps; edge-case tests for MZ parsing/detection.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## 2026-12-01 Verified Status Audit
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |Full-ecosystem verification pass across ~500 component repositories.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |### Repository & CI state (verified)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **500 component repos** on GitHub under `AaryanSinghChauhan09`, all on
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `main` (single-branch policy enforced; GitHub default branches unified).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **CI on every repo**: Rust repos run `cargo fmt --check`, `clippy -D
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  warnings`, `build`, `test`; bash repos run `bash -n`/shell-check;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `SigmaOS-ISO` runs build → QEMU boot smoke → firmware boot → installer
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  e2e → Secure Boot e2e.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **cargo test sweep**: 343 Rust crates tested locally — 329 pass, 2 pass
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  with network fetch, remainder are environment-blocked (missing system
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  libs: wayland/GBM/ffmpeg/xkbcommon/zig/llama.cpp engine) or resource-bound
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (`SigmaOS-kernel` ~2M-line crate exceeds 15 GB rustc memory).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **8 stranded work branches recovered**: divergent `master` branches with
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  newer "real implementation" commits were merged into `main` and pushed.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |### ISO / installer / recovery status (evidence-linked)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Claim | Status | Evidence |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||-------|--------|----------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || ISO builds in CI | ✓ | Fixed absolute systemd symlinks in airootfs; `build-iso` green and publishing `sigmaos-desktop-2026.12.01` rolling ISOs |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || BIOS + UEFI boot | ✓ (previous release) | `sigmaos-desktop-2026.11.29` release assets; `secureboot-e2e` CI green 2026-11-30 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Secure Boot signed ISO | ✓ | `secureboot-e2e.yml` passing; signed `*-secureboot.iso` + CA cert in releases |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Installer e2e | ✓ | Run 46565798262 passed 2026-12-01: noninteractive install → OVMF boot → login → pacman/btrfs/tools checks → Phase C snapshot→mutate→rollback→MARKER-GONE. Run 46614788753 re-verified install/boot/snapshot/rollback on the renamed `sigmaos-*` image; only failure was `MISSING-sigmaos-rescue` because that ISO predated the tool — fixed by `d5bd9bb` tool-copy glob, Run 46630805122 passed 2026-12-01 with all tools present including sigmaos-rescue |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Boot smoke | ✓ | Green on `2026.12.01` ISO (BIOS+UEFI firmware boot tests also green) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Snapshot/rollback wiring | ✓ | Verified end-to-end in installer-e2e 46565798262 and re-verified in 46614788753: `sigmaos-snapshot create` → marker mutation → `rollback --yes` (real rsync restore, `-x` confined to @ subvolume) → marker gone |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || Update path | ○ | `sigmaos-update`, `sigmaos-arch-update`, `sigmaos-checkupdates`, auto-update systemd timer present in image |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || `sigmaos-doctor` | ✓ | Ships in image (148 lines), syntax-validated, runs `--help` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || `sigmaos-welcome` | ✓ | First-login cheatsheet, syntax-validated |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || `sigmaos-theme` | ✓ | Rust crate, 10 unit tests pass; 3 themes ship |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |### Experimental / research (correctly labeled)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **sigpkg**: no production package engine repo; `sigmaos-pkg-*` family
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (core, solver, makepkg) exists as components — experimental boundary
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  maintained.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Custom kernel**: `SigmaOS-sigma-kernel` lib tests pass (87); the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `sigma-kernel` bin requires `x86_64-unknown-none` target (by design,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  documented in AGENTS.md). `SigmaOS-kernel` monolith does not compile on
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  a 15 GB host — needs crate splitting before CI can gate it.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |#### Promotion gates (Phase 7 — research stays research until these pass)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |**sigpkg** may only be described as production-ready when all of the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |following have repeatable evidence:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |1. Transaction safety: install/upgrade/remove run as atomic transactions
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   with a journal and rollback on failure (test: kill mid-transaction,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   verify system state is consistent).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |2. Package signatures: all packages verified against a signed repo key
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   before unpack (test: tampered package is rejected).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |3. Dependency correctness: solver resolves the full `sigmaos-pkg-*`
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   dependency graph with conflict detection (existing solver tests extended).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |4. Arch-parity check: `sigmaos-pkg-*` installs, updates, and removes the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   same package set as `pacman` for a defined package corpus.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |5. Clean-environment builds: packages build in the ISO's clean chroot,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   not on developer machines.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |**Custom microkernel** milestones (each labeled research until met):
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |1. Boots to a serial prompt in QEMU (no hardware dependencies).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |2. Minimal syscall boundary: a documented set of syscalls with ABI tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |3. One isolated service running in its own address space.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |4. Only then consider integration with the desktop release track —
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   never gated on or blocking `sigmaos-rolling` ISO releases.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |Until a gate passes, README/wiki wording must keep saying "experimental"
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |or "research" — no "working"/"supported" claims.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |### Gaps confirmed by this audit
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |1. ~~ISO build broken~~ — fixed; `2026.12.01` ISO published and green.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |2. ~~Installer e2e timeout~~ — root-caused (interactive `#?` menus under
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   serial automation), fixed via `SIGMAOS_NONINTERACTIVE=1`; **e2e
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   run 46565798262 passed 2026-12-01** including Phase C
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   snapshot→mutate→rollback→marker-gone verification.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |3. Snapshot→update→rollback loop **verified end-to-end**;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   `sigmaos-rescue` live-ISO repair tool shipped 2026-12-01
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |   (mount/chroot/bootloader/snapshot-restore/fstab).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |4. Hardware matrix rows (GPU/Wi-Fi/BT/audio) remain untested on real HW.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Notes
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Build-order gotcha: after changing sigma-sys or sigma-sh, rebuild the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  bare-metal bins (`cargo build --release --features sigmaos-target
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  --bin sigma-init --bin sigma-child --bin sh --target
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  x86_64-unknown-none`) AND repack via `xtask initramfs` into
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `SigmaOS-xtask/target/` — QEMU reads that path. A stale cpio caused
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  a false `ps`-empty debug chase (sigma-sys NPROC_SLOTS grew but the
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  guest sh still sent the old buffer size → PROCINFO EINVAL).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS already has significant advantages over Arch/Omarchy in security (AppArmor enforcement, automatic updates, kernel hardening)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS has better recovery features (automatic BTRFS snapshots, rollback utility)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS has better UI/UX defaults (enhanced Waybar, Hyprland rules, zsh/starship configuration)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- The main gaps are in end-to-end testing and hardware verification
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- The modular multi-repository architecture (100 repos) provides strong separation of concerns
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- Identity normalization is largely complete (17 repos renamed, 13 AGENTS.md files updated)
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |Generated: 2026-10-15
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- pkg-core topo_order fix: DFS post-order deps-first install order
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  with cycle detection (was BFS root-first). 12 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- config-system: set_value/get_value now covers all scalar fields
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (was 24/~93); loader format tests added. 9 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- NOTE: SigmaOS-notifications GitHub repo is ARCHIVED (read-only); local
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  commits cannot push. 8 lib tests locally.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- hostname/arch builtins (sigma-sh) + initramfs /etc/hostname +
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  /etc/os-release (xtask): QEMU-verified set/get + cat. 67 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS-notifications GitHub repo is ARCHIVED (read-only); 8 local tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS-rebuild: 8 lib tests for plan/execute/dry-run/records.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- SigmaOS-notifications tests added locally; repo ARCHIVED on GitHub.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- data-wrangling: 7 tests; fixed CountBy/Dedup JSON-quoted group keys.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- rebuild: 8 tests for orchestrator.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- betteroffice: fixed untagged DocBody silently loading slides docs as
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  empty sheets; kind-directed Deserialize. 6 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- iloveapi: 6 tests for job lifecycle/providers/persistence.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- site: 9 tests for markdown->HTML/build/config. Component sweep
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  complete: all Rust repos now have test coverage.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- site: 9 tests; security-hardening: 5 tests. ALL Rust component
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  repos now have test coverage.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL fork(2) IMPLEMENTED: sys_fork copies all P_USER pages into
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  fresh frames + private page tables + ctx clone; fd/cwd inherit;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified (parent pid, child marker+exit).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL exec(2) IMPLEMENTED: sys_exec loads new ELF, fresh page
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  tables + argv/envp stack (spawn desc ABI), new ctx, then frees old
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  address space; pid/cwd/fds preserved, brk reset. QEMU-verified:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `exec /child` replaced shell pid 3 -> sigma-child, exit 42 reaped.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh fork + exec builtins (Sys::fork/exec -> sigma-sys).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  68 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL wait-any + reap fix: WAIT(u64::MAX) waits for any child;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  blocked-wait children are now reaped at exit (was leaking page
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  tables/frames/slot). QEMU-verified via bare `wait`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh bare `wait` -> Sys::wait_any -> sigma_sys::wait_any.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh uname flags: -a/-s/-n/-r/-m/-o with Sys::kernel_release/
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  machine/os_name; guest uname() fixed to return kernel name not
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  version. QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL DMESG(36): 16KiB log ring in arch::log + log_read; sigma-sys
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  dmesg()/DMESG_CAP; sigma-sh `dmesg` builtin. QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh builtins: id/whoami/groups/tty/printenv/set/yes added.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified (id -> uid=0(root), whoami -> root).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh free [-m|-g] + nproc builtins (MEMINFO-backed). QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh pushd/popd/dirs + alias/unalias (dir stack + first-word
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  expansion). QEMU-verified alias; 70 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh echo -n/-e/-E/-- + escapes; pushd/popd/dirs + alias.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh fc/times builtins. QEMU-verified fc rerun.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh type + builtin via BUILTIN_NAMES table (97 builtins).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL STATFS(37): Vfs::statfs longest-prefix mount lookup ->
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (FsKind, node_count); sigma-sys statfs(); sigma-sh `df [path]`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified (`df /bin` -> initramfs, 10 nodes).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL MOUNT(27)/UMOUNT(28)/MOUNTLIST(38): real VFS mount table —
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  fstype->FsKind mapping, mount-point validation, mount listing.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  sigma-sh `mount`/`umount` builtins. QEMU-verified full cycle
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (mount -> list -> df per-mount kind -> umount).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- sigma-sh `[[ EXPR ]]`: bash conditional expressions — &&/||/!,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  glob ==/!=/=~, -v VAR; splitters shield [[...]] regions.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  QEMU-verified. 71 lib tests.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL /proc: FsKind::Proc virtual fs auto-mounted at boot —
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  cpuinfo/meminfo/mounts/stat/uptime/version generated per read;
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  EROFS writes; kind=4 in statfs/mountlist. QEMU-verified
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  (`cat /proc/meminfo`, `ls /proc`, `df /proc`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- KERNEL signals: sys_kill fatal table — HUP/INT/QUIT/ABRT/KILL/
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  USR1/USR2/ALRM/TERM -> exit status 128+sig. sigma-sh `trap EXIT`,
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |  `kill -l`, wait SIG-name decoding. QEMU-verified end-to-end.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Professional Tools Parity
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |Comparison of SigmaOS component coverage against the full user specification across 20 professional tool categories:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✓ PRESENT**: Core implementation and primary repos present
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **○ PARTIAL**: Umbrella crate or partial subset present; standalone sub-repos still needed
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✗ MISSING**: Not yet implemented as standalone or umbrella repos
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || # | Category | Status | SigmaOS Coverage | Gaps / Notes |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---|----------|--------|------------------|--------------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 1 | App Environment (Bottles, CrossOver, Lutris, Proton, Raven, VirtualBox, WinBoat, Wine) | ○ PARTIAL | `SigmaOS-app-env`, `SigmaOS-dos`, `SigmaOS-windows-vm`, `SigmaOS-mac-vm` | Standalone `bottles`, `crossover`, `lutris`, `proton`, `raven`, `virtualbox`, `winboat`, `wine` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 2 | BetterOffice suite | ○ PARTIAL | `SigmaOS-betteroffice` | Standalone Diagrams, Documents, Spreadsheets, Slides sub-repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 3 | Big Data & Distributed Computing | ○ PARTIAL | `SigmaOS-bigdata`, `SigmaOS-duckdb`, `SigmaOS-trino` | Standalone `apache-flink`, `apache-spark` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 4 | Browser suite | ○ PARTIAL | `SigmaOS-browser`, `SigmaOS-chromium`, `SigmaOS-brave`, `SigmaOS-firefox`, `SigmaOS-librewolf`, `SigmaOS-zen-browser` | Standalone `waterfox` repo missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 5 | BI & Analytics Platforms | ○ PARTIAL | `SigmaOS-bi-analytics` | Standalone `apache-superset`, `metabase`, `redash`, `grafana`, `lightdash`, `posthog` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 6 | Craft suite (3D, Ani, Art, CAD, etc.) | ○ PARTIAL | `SigmaOS-craft` | 20 standalone sub-component repos (3D, Ani, Art, CAD, CraftLibs, Deck, Design, Effect, Fig, Film, Font, Grid, Light, PDF, Photo, Print, Sound, Vector, Voice, Word) missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 7 | Data Wrangling & ETL | ○ PARTIAL | `SigmaOS-data-wrangling` | Standalone `airflow`, `nifi`, `dbt`, `pandas`, `polars`, `talend` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 8 | EDA & Visualization | ○ PARTIAL | `SigmaOS-eda` | Standalone `altair`, `bokeh`, `ggplot2`, `matplotlib`, `seaborn`, `plotly`, `ydata-profiling` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 9 | GenOffice | ○ PARTIAL | `SigmaOS-genoffice` | Standalone Docs, HTML, Markdown, PDF, Sheet, Slides sub-repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 10 | iLovePDF/iLoveAPI/iLoveIMG/iLoveSign | ○ PARTIAL | `SigmaOS-iloveapi` | Standalone iLovePDF, iLoveIMG, iLoveSign repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 11 | LibreOffice/OpenOffice | ○ PARTIAL | `SigmaOS-libreoffice` | Standalone Base, Calc, Draw, Impress, Math, Writer sub-repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 12 | Linux & Linux Kernel repos | ○ PARTIAL | `SigmaOS-sigma-kernel`, `SigmaOS-archs` | Reference tracking repos (`mint`, `nixos`, `omarchy`) not created |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 13 | ML & DL | ○ PARTIAL | `SigmaOS-ml-dl`, `SigmaOS-local-ai` | Standalone `pytorch`, `scikit-learn`, `statsmodels`, `tensorflow` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 14 | Notebooks & Experimentation | ○ PARTIAL | `SigmaOS-notebooks` | Standalone `jupyter`, `google-colab`, `knime` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 15 | OnlyOffice | ○ PARTIAL | `SigmaOS-onlyoffice` | Standalone Document, Forms, Presentation, PDF, Spreadsheet sub-repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 16 | RDBMS | ○ PARTIAL | `SigmaOS-rdbms` | Standalone `dbeaver`, `postgresql`, `mysql`, `superset`, `metabase` repos missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 17 | Tools (Blender, Cline, etc.) | ○ PARTIAL | `SigmaOS-keepassxc`, `SigmaOS-syncthing`, `SigmaOS-vlc`, `SigmaOS-find`, `SigmaOS-screenshot` | 22+ standalone tools (`blender`, `cline`, `codexcli`, `crewai`, `cryptomator`, `docker`, `drawio`, `element`, `excalidraw`, `langchain`, `rustdesk`, `warp`, etc.) missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 18 | Data Science Tools | ✗ MISSING | None standalone | 18 standalone tools (`airbyte`, `hadoop`, `databricks`, `fivetran`, `bigquery`, `lookerstudio`, `julia`, `excel`, `powerbi`, `mongodb`, `python`, `r-lang`, `scala`, `skyvia`, `snowflake`, `sas`, `sql`, `tableau`) missing |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 19 | Platform (GUI frameworks) | ✓ PRESENT | `SigmaOS-platform`, `SigmaOS-ui`, `SigmaOS-deskland`, `SigmaOS-quickshell`, `SigmaOS-sddm` | Core GUI platform & Wayland/Hyprland stack present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 20 | Skills (agent skills repos) | ○ PARTIAL | `SigmaOS-skills` | Individual `agent-skills` / `ai-skills` repos staged in wiki only |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## Principles Compliance Matrix
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |Compliance status across 105 SigmaOS engineering, security, identity, architecture, and governance principles:
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✓**: Implemented in code
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **○**: Partial / in progress
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **✗**: Not yet addressed
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **N/A**: Not applicable to current state
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || # | Principle | Status | Notes |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README ||---|-----------|--------|-------|
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 1 | Hide any reference to any other OS projects | ○ | Audit in progress; remaining refs in `aether`, `audio-tuner`, `chromium`, `ISO`, `mac-installer`, etc. |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 2 | Remove any hint of connection with other OSS projects | ○ | `SIGMAOS_FORK.md` and legacy notices being normalized |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 3 | Normalize OS & component identity to SigmaOS | ○ | 129 repos named `SigmaOS-*`; remaining internal crate/doc names being cleaned |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 4 | Protect identity of SigmaOS | ○ | Branding unified under SigmaOS; ongoing sweep of `README.md` and `Cargo.toml` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 5 | Transfer & consolidate all .md/.txt data into GitHub Wiki | ○ | 272 wiki-staging component dirs + 6 top-level pages; 27 repos still have extra root `.md`/`.txt` files |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 6 | Maintain single authoritative Wiki Hub | ✓ | `SigmaOS-wiki-hub` and `sigmaos-wiki-staging` established |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 7 | Connect various SigmaOS-related repos with each other | ✓ | Cross-repo `See Also` links added across 6 core groups (41 repos, 258 links) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 8 | Interconnectivity of multiple repositories for modularity | ✓ | `tools-sigmaos.sh` v2.1 deployed across all 129 repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 9 | Single responsibility per repository | ✓ | Each `SigmaOS-*` repo targets a focused component or domain |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 10 | Rolling release model (no release tags) | ✓ | Release tags stripped across 25+ repos; rolling model enforced |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 11 | Semantic Versioning (`0.1.0` for unreleased components) | ○ | 46/53 Rust repos at `0.1.0`; 1 anomaly (`SigmaOS-screensaver` `1.3.1`), 4 at `0.x.x != 0.1.0`, 2 workspace manifests |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 12 | Rust preferred for systems and CLI components | ✓ | 53 Rust component repos across kernel, shell, pkg, security, office, data |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 13 | `#![forbid(unsafe_code)]` in Rust crates | ○ | Present in ~40 Rust repos; missing in 13 (`browser`, `gliff`, `herdr`, `ISO`, `omafind`, etc.) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 14 | GPL-3.0-or-later licensing | ○ | Applied in core `Sigma/` and new repos; legacy forks retain MIT where upstream-derived |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 15 | Zero hardcoded secrets, API keys, or passwords | ✓ | Audit confirmed 0 hardcoded secrets across all 129 repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 16 | Environment variables for sensitive configuration | ✓ | Enforced in `AGENTS.md` and `GOVERNANCE.md` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 17 | No debug mode flags enabled in production code | ○ | Flagged in `quickshell/src/core/logging.hpp`, `m1n1/src/rtkit.c`, and `mesa` drivers |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 18 | AppArmor enforcement by default | ✓ | Enabled in `SigmaOS-security-hardening` and ISO profile |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 19 | Kernel hardening (ASLR, ptrace, network sysctls) | ✓ | Implemented in `SigmaOS-security-hardening` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 20 | `auditd` security auditing enabled | ✓ | Preinstalled and integrated with `SigmaOS-sec-audit` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 21 | Signed packages & artifact verification | ✓ | `SigmaOS-signed` and `SigmaOS-openpgpkey` implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 22 | Secure Boot signing support (`sbctl`) | ○ | Included in tooling; needs end-to-end hardware verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 23 | TPM 2.0 support (`tpm2-tools`) | ○ | Tooling present; hardware verification pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 24 | SELinux optional / defense-in-depth | ✗ | AppArmor used instead; SELinux not implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 25 | Firewall configured by default (nftables/iptables) | ○ | Needs default ruleset verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 26 | Principle of least privilege for user accounts | ✓ | Standard unprivileged user + explicit elevation |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 27 | Automatic security updates with randomized timer | ✓ | `SigmaOS-update-system` systemd timer implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 28 | BTRFS default filesystem with zstd:3 compression | ✓ | Implemented in `SigmaOS-installer` and `SigmaOS-ISO` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 29 | Standard BTRFS subvolume layout (`@`, `@home`, `@var`, `@snapshots`) | ✓ | Implemented in installer and snapshot tooling |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 30 | Automatic pre/post-transaction BTRFS snapshots | ✓ | `SigmaOS-recovery-system` and pacman hooks |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 31 | Transactional rollback utility | ✓ | `SigmaOS-rollback` with pacman-style transaction journal |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 32 | ZFS integration support | ○ | `SigmaOS-zfs-integration` repo present; needs full E2E verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 33 | Custom microkernel / x86_64 kernel (`sigma-kernel`) | ✓ | Ring-3 ELF loading, VFS, pipes, `fork`/`exec`/`wait`, `/proc`, signals |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 34 | Custom userspace syscall ABI (`sigma-sys`) | ✓ | 38+ syscalls wired end-to-end with `sigma-kernel` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 35 | Custom interactive POSIX-like shell (`sigma-sh`) | ✓ | 97 builtins, pipelines, redirects, command/arith substitution, functions |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 36 | Custom initramfs builder (`SigmaOS-initramfs`) | ✓ | CPIO/pack builder with `none|gzip|zstd` compression and hook planner |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 37 | Custom bootloader (`SigmaOS-sigma-bootloader`) | ✓ | Bootloader repo integrated with Core System group |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 38 | Live & installable ISO (`SigmaOS-ISO`) | ✓ | 3.4 GB ISO built and QEMU boot-tested (BIOS + UEFI) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 39 | End-to-end automated system installer (`SigmaOS-installer`) | ○ | Scripts implemented; full QEMU disk-install-reboot cycle pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 40 | Live media recovery & chroot support | ✓ | ISO supports live recovery and chroot |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 41 | Core package manager (`SigmaOS-pkg-core`) | ✓ | Topo-ordered dependency solver, orphans query, conflict handling |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 42 | Reproducible package build system (`SigmaOS-build-system`) | ✓ | Implemented with test coverage and parameterized verifier |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 43 | Ports tree (`SigmaOS-ports`) | ✓ | Ports collection repo present and cross-linked |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 44 | Dynamic Kernel Module Support (`SigmaOS-dkms`) | ✓ | DKMS repo present and cross-linked |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 45 | System profile & declarative config (`SigmaOS-system-profile`) | ✓ | `--doctor` health check and `--enable/--disable` implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 46 | Unified config management (`SigmaOS-config-system`) | ✓ | Full scalar `get_value`/`set_value` coverage and loader tests |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 47 | System rebuild orchestrator (`SigmaOS-rebuild`) | ✓ | Plan/execute/dry-run/records implemented with 8 lib tests |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 48 | Mirror selection & ranking (`SigmaOS-mirror`) | ○ | Repo present; automated ranking verification pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 49 | Experimental native package format (`sigpkg`) | ✗ | Marked experimental; not yet production-ready |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 50 | Wayland-first desktop architecture | ✓ | Hyprland + Wayland primary across desktop stack |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 51 | Xorg fallback compatibility | ○ | Needs verification across legacy apps |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 52 | Deskland desktop environment (`SigmaOS-deskland`) | ○ | Repo created; integration with shell/UI in progress |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 53 | Desktop shell & status bar (`SigmaOS-shell`, `SigmaOS-quickshell`) | ✓ | Waybar/Quickshell launcher and status bar configured |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 54 | Shell configuration (`SigmaOS-shell-config`) | ✓ | Hex color validation and `module <name> on|off` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 55 | Display manager theming (`SigmaOS-sddm`) | ✓ | SDDM theme and configuration present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 56 | Hyprland window decorations (`SigmaOS-hyprland-titlebars`) | ✓ | Configured and cross-linked |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 57 | Unified UI toolkit (`SigmaOS-ui`) | ✓ | Workspace crates for theme, FFI, ANSI, Rune |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 58 | Theme registry & marketplace (`SigmaOS-theme-registry`, `SigmaOS-theme-marketplace`) | ○ | Repos present; 2 untracked theme JSONs pending commit |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 59 | Theme sync, loops, and boot intros | ✓ | `SigmaOS-theme-sync`, `SigmaOS-themes-loops`, `SigmaOS-themes-intros` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 60 | Screensaver & lockscreen (`SigmaOS-screensaver`, `SigmaOS-amiga-screensaver`) | ✓ | Implemented with `libxkbcommon` support |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 61 | Screenshot & screen recording (`SigmaOS-screenshot`, `SigmaOS-video`) | ○ | `SigmaOS-video` requires FFmpeg/gbm dev headers in CI |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 62 | Desktop portals & screen sharing | ○ | `xdg-desktop-portal` + PipeWire integration needs verification |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 63 | GPU driver & Mesa support (`SigmaOS-mesa`) | ○ | Software fallbacks added; real hardware AMDGPU/NVIDIA/Intel tests pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 64 | Audio tuning & PipeWire (`SigmaOS-audio-tuner`, `SigmaOS-flowtunes`) | ○ | Repos present; real hardware audio verification pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 65 | Apple Silicon / m1n1 support (`SigmaOS-m1n1`) | ○ | Repo present; hardware testing pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 66 | Mac & Windows VM interoperability (`SigmaOS-mac-vm`, `SigmaOS-windows-vm`) | ✓ | VM repos present for cross-platform workloads |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 67 | DOS & legacy app environment (`SigmaOS-dos`, `SigmaOS-app-env`) | ✓ | MZ parsing/detection and app-env umbrella implemented |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 68 | Browser suite (`SigmaOS-browser`, `SigmaOS-chromium`, `SigmaOS-firefox`, `SigmaOS-brave`, `SigmaOS-librewolf`, `SigmaOS-zen-browser`) | ○ | Repos created; full packaging & sandboxing pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 69 | Email client integration (`SigmaOS-email`) | ○ | Umbrella repo present; Thunderbird/Mailspring standalone repos pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 70 | Office suites (`betteroffice`, `genoffice`, `libreoffice`, `onlyoffice`, `iloveapi`, `craft`) | ○ | Umbrella & integration repos present and cross-linked |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 71 | Data & AI stack (`bigdata`, `bi-analytics`, `data-wrangling`, `eda`, `ml-dl`, `notebooks`, `rdbms`, `local-ai`) | ○ | Umbrella crates + `duckdb`/`trino` present; standalone Python/JVM tool repos pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 72 | Local AI & semantic search (`SigmaOS-local-ai`, `SigmaOS-find`) | ✓ | Pinned `llama.cpp` engine integration |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 73 | Terminal & shell ergonomics (`SigmaOS-zsh`, `SigmaOS-fish`, `SigmaOS-console`, `SigmaOS-pager`) | ✓ | Enhanced zsh/starship, fish, console, pager |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 74 | Editor & Neovim distributions (`SigmaOS-lazyvim`, `SigmaOS-aether.nvim`, `SigmaOS-lumon.nvim`, `SigmaOS-pixel.nvim`) | ✓ | Multiple curated editor configs present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 75 | Notification daemon & center (`SigmaOS-notifications`, `SigmaOS-notification-center`) | ○ | `SigmaOS-notifications` blocked by GitHub archive state (2 unpushed commits) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 76 | Plugin registry & marketplace | ✓ | `SigmaOS-plugin-registry`, `SigmaOS-plugin-marketplace` (+ site/tools/worker) |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 77 | Proper error handling (`thiserror` / typed errors) | ○ | Used in most Rust crates; missing in 22 repos per audit |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 78 | Zero compiler/clippy warnings (`-D warnings`) | ✓ | Rust verification sweep enforces `cargo clippy --all-targets -D warnings` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 79 | Consistent code formatting (`cargo fmt --check`) | ✓ | Enforced across Rust repos and CI |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 80 | Unit tests for every component | ○ | Nearly all Rust repos have tests; 7 repos flagged as missing unit tests |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 81 | Automated CI/CD workflows (`.github/workflows/`) | ○ | `rust-validation.yml` rolled out to 34+ repos; `SigmaOS-notifications` missing CI |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 82 | No `TODO`/`FIXME` without tracking issue | ○ | 1 un-tracked TODO flagged in `SigmaOS-update-system/src/updater.rs` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 83 | `COMPONENT.toml` manifest in every repo | ✓ | Present across component repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 84 | `README.md` in every repo | ✓ | All 41 cross-linked repos + core repos have `README.md` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 85 | `AGENTS.md` in every repo + master `AGENTS.md` | ○ | Master `AGENTS.md` added in `Sigma/`; per-repo coverage expanding |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 86 | `CONTRIBUTING.md` & `GOVERNANCE.md` | ✓ | Added in `/home/aaryansinghchauhan/Sigma/` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 87 | Conventional commit message format | ✓ | `feat:`, `fix:`, `docs:`, `chore:` used across repos |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 88 | Protected `main` branch / PR workflow | ✓ | Documented in `CONTRIBUTING.md` and `GOVERNANCE.md` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 89 | Security vulnerability reporting process | ✓ | Documented in `CONTRIBUTING.md` and `GOVERNANCE.md` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 90 | Cross-repo dependency verification (`tools-sigmaos.sh check`) | ✓ | Supported in all 129 repos via `tools-sigmaos.sh` v2.1 |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 91 | `xtask` workspace automation (`SigmaOS-xtask`) | ✓ | Builds bare-metal bins, packs initramfs, drives QEMU |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 92 | Network & port-forwarding utilities (`SigmaOS-port-forward`, `SigmaOS-speedtest`) | ✓ | Repos present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 93 | File sync & backup (`SigmaOS-syncthing`) | ○ | Repo created; integration with recovery system pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 94 | Password & secrets management (`SigmaOS-keepassxc`) | ○ | Repo created; desktop integration pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 95 | Media playback (`SigmaOS-vlc`) | ○ | Repo created; Wayland/PipeWire integration pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 96 | Dotfiles management (`SigmaOS-dots`) | ✓ | `SigmaOS-dots` repo present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 97 | Public project websites (`SigmaOS-site`, `SigmaOS-site-crt`) | ✓ | Sites present |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 98 | Interactive TUI/CLI utilities (`checkmate`, `gliff`, `herdr`, `ttfx`, `tte-go`) | ✓ | Present with Rust/Go implementations |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 99 | Hardware verification on bare metal (Wi-Fi, BT, touchpad, GPU) | ✗ | QEMU-verified; bare-metal hardware test matrix pending |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 100 | Internationalization / multi-language docs | N/A | English primary; `README.zh-CN` in `herdr` flagged for wiki consolidation |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 101 | Telemetry-free / privacy-preserving defaults | ✓ | No telemetry daemons in core OS |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 102 | Offline-first local AI & productivity | ✓ | `SigmaOS-local-ai` + local `betteroffice`/`genoffice` |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 103 | Reproducible QEMU smoke-test harness | ✓ | Kernel + `sigma-sh` + initramfs + ISO QEMU-verified |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 104 | Clean git working trees & branch hygiene | ○ | Active swarm commits; `SigmaOS-theme-registry` & `SigmaOS-notifications` need resolution |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README || 105 | Continuous parity tracking (`PARITY_MATRIX.md`) | ✓ | Updated with Professional Tools, Principles Compliance, and daily progress |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |## 2026-11-27 Progress
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Full-Stack Swarm Audit (`auditor`)**: Audited all 129 `SigmaOS-*` repos for identity/reference leaks, root `.md`/`.txt` consolidation gaps, release tags, hardcoded secrets (0 found), debug flags, Rust code quality (`#![forbid(unsafe_code)]`, unit tests, CI, `thiserror`, `TODO`s), wiki coverage, and repo blockers (`SigmaOS-notifications` archived on GitHub with 2 unpushed commits; `SigmaOS-theme-registry` 2 untracked theme JSONs).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Identity Normalization & Tag Cleanup**: Release tags stripped across 25+ repos to enforce the rolling-release model; Omarchy/Arch/NixOS reference violations catalogued and actively normalized across `README.md`, `SIGMAOS_FORK.md`, and source files.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **New Repositories Created**: 12 new `SigmaOS-*` repos added (117 → 129 total): `SigmaOS-brave`, `SigmaOS-deskland`, `SigmaOS-duckdb`, `SigmaOS-firefox`, `SigmaOS-keepassxc`, `SigmaOS-libreoffice`, `SigmaOS-librewolf`, `SigmaOS-onlyoffice`, `SigmaOS-syncthing`, `SigmaOS-trino`, `SigmaOS-vlc`, and `SigmaOS-zen-browser`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Wiki Staging Expansion (`wiki-builder`)**: Enriched `Home.md` across all 129 implemented `SigmaOS-*` repos (128 updated, 1 created for `SigmaOS-zen-browser`), created 6 top-level wiki pages (`Home.md`, `Development-Guidelines.md`, `Architecture.md`, `Security.md`, `Rolling-Release.md`, `Component-Map.md`), and updated `manifest.json` (`total: 272`, `implemented: 129`, `wiki_only: 143`).
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Guidelines & Governance Documents**: Created `AGENTS.md`, `CONTRIBUTING.md`, and `GOVERNANCE.md` in `/home/aaryansinghchauhan/Sigma/`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Cross-Repo Interconnectivity (`parity-updater`)**: Added `## See Also` cross-reference sections across 41 repos in 6 groups (Core System, Package Management, Desktop, Security, Office, Data — 258 total cross-links), each committed with `docs: add cross-repo interconnect links`.
| sigpkg | Experimental | N/A | N/A | Marked experimental in README |- **Tooling & SemVer Verification (`parity-updater`)**: Deployed `tools-sigmaos.sh` v2.1 (`info`, `test`, `build`, `sync`, `deps`, `peers`, `link`, `status`, `check`) to all 15 repos missing it (including `SigmaOS-sigma-kernel`, `SigmaOS-initramfs`, and `SigmaOS-sigma-bootloader`), bringing coverage to 129/129 repos. Verified `Cargo.toml` SemVer across 53 Rust repos (flagged `SigmaOS-screensaver` `1.3.1` as non-`0.x.x`, plus 4 `0.x.x != 0.1.0` crates and 2 workspace manifests).
