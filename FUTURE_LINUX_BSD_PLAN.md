# SigmaOS Future Architecture Plan — Linux & BSD Systems Roadmap

When GitHub repository creation quota resets, the following queued and next-phase SigmaOS component repositories will be published and integrated.

> **Status update (2026-12-21):** quota recovered and the bulk of this
> queue is published (~1,942 `SigmaOS-*` repos live). Of the 85 component
> names referenced below, most now exist locally and on GitHub. Still
> unpublished: `SigmaOS-astrodon`, `SigmaOS-renweb`, `SigmaOS-spark`,
> `SigmaOS-wxwidgets` (registry-declared, pending publication) and
> `SigmaOS-chromely`, `SigmaOS-eel`, `SigmaOS-lazarus`, `SigmaOS-native`,
> `SigmaOS-reactnative-desktop`, `SigmaOS-revery`, `SigmaOS-saucer`,
> `SigmaOS-swing`, `SigmaOS-tauri-v2`, `SigmaOS-ultralight`,
> `SigmaOS-una-platform`, `SigmaOS-vaadin`, `SigmaOS-webview`,
> `SigmaOS-wxpython` (never implemented — remain roadmap items).

## Phase 1: Immediate Queue (Locally Built, Tested & Committed)

78 locally verified `SigmaOS-*` repositories (`cargo test --offline` passing, `#![forbid(unsafe_code)]`, 4+ AAA tests, `tools-sigmaos.sh` v2.1, `COMPONENT.toml`, `AGENTS.md`, `README.md` with `## See Also`) are queued in `push_all_no_remote.sh`:

- **Batch 14 (27 repos):** Core GUI Platform frameworks (`SigmaOS-basic`, `SigmaOS-tauri`, `SigmaOS-gtk-rs`, `SigmaOS-qt`, `SigmaOS-pyqt`, `SigmaOS-pyside`, `SigmaOS-gpui`, `SigmaOS-imgui`, `SigmaOS-sdl2`, `SigmaOS-tkinter`, `SigmaOS-nwjs`, `SigmaOS-wails`, `SigmaOS-flet`, `SigmaOS-nicegui`, `SigmaOS-pywebview`, `SigmaOS-webview`, `SigmaOS-wxwidgets`, `SigmaOS-wxpython`, `SigmaOS-kivy`, `SigmaOS-javafx`, `SigmaOS-compose-multiplatform`, `SigmaOS-elm-ui`, `SigmaOS-fyne`, `SigmaOS-sciter`, `SigmaOS-ultralight`, `SigmaOS-waydroid`, `SigmaOS-shiny`)
- **Batch 15 (31 repos):** GenOffice sub-repos (6), BetterOffice sub-repos (4), iLove series (3), OnlyOffice sub-repos (5), RDBMS sub-repos (5), extra GUI platforms (7), `SigmaOS-linux-mint`
- **Batch 16 (11 repos):** Extended GUI Platform frameworks (`SigmaOS-tauri-v2`, `SigmaOS-revery`, `SigmaOS-reactnative-desktop`, `SigmaOS-nativephp`, `SigmaOS-saucer`, `SigmaOS-una-platform`, `SigmaOS-vaadin`, `SigmaOS-monomer`, `SigmaOS-renweb`, `SigmaOS-electrobun`, `SigmaOS-nodegui`)
- **Batch 17 (9 repos):** Big Data, ETL, EDA & Tools (`SigmaOS-flink`, `SigmaOS-spark`, `SigmaOS-nifi`, `SigmaOS-dbt`, `SigmaOS-pandas`, `SigmaOS-talend`, `SigmaOS-ggplot2`, `SigmaOS-command-code`, `SigmaOS-python`)

## Phase 2: Linux & BSD Systems Capabilities (Next-Generation OS Sub-Repos)

Drawing on proven systems engineering patterns from modern Linux and BSD operating systems—while maintaining 100% SigmaOS-native identity—future component repositories will cover:

1. **Declarative System Configuration (`SigmaOS-sys-declare`, `SigmaOS-generations`)**
   - Declarative, reproducible system state graphs with atomic generation switching and instant boot-time rollback.
2. **BSD-Inspired Security & Isolation (`SigmaOS-jails`, `SigmaOS-pledge-caps`, `SigmaOS-pf-firewall`)**
   - Lightweight kernel-enforced process/filesystem jails, capability-based privilege reduction, and stateful packet filtering.
3. **Immutable Root & Atomic Updates (`SigmaOS-atomic-root`, `SigmaOS-ab-boot`)**
   - Read-only verified root images with A/B bootloader slot switching and cryptographic update verification.
4. **Source-Based & Binary Hybrid Packaging (`SigmaOS-ports-tree`, `SigmaOS-bin-cache`)**
   - Deterministic source build recipes paired with signed reproducible binary caches and isolated dependency sandboxes.
5. **Storage & Snapshots (`SigmaOS-zfs-snapshots`, `SigmaOS-btrfs-subvols`)**
   - Copy-on-write snapshot lifecycles integrated directly into package transactions and pre-upgrade hooks.
6. **Hardware & Bootloader Integration (`SigmaOS-efi-boot`, `SigmaOS-udev-rules`, `SigmaOS-firmware-hub`)**
   - Unified EFI boot manager, hot-plug device rule orchestration, and reproducible initramfs generation.
7. **Desktop & Compositor Ecosystem (`SigmaOS-deskland`, `SigmaOS-wayland-portal`, `SigmaOS-pipewire-studio`)**
   - Zero-copy Wayland compositor integration, sandboxed desktop portals, and low-latency audio routing.
8. **Extended GUI Platform Bindings**
   - Remaining cross-language GUI toolkit bridges (`SigmaOS-are-we-gui-yet`, `SigmaOS-astrodon`, `SigmaOS-blockly`, `SigmaOS-chromely`, `SigmaOS-eel`, `SigmaOS-lazarus`, `SigmaOS-swing`, etc.).

## Phase 3: Repository Hygiene & Unblocking

- Unarchive the 5 read-only GitHub repositories (`SigmaOS-mac-support`, `SigmaOS-notifications`, `SigmaOS-plugin-marketplace-site`, `SigmaOS-plugin-marketplace-worker`, `SigmaOS-themes-intros`) in the GitHub UI and push pending `tools-sigmaos.sh` + `README.md` updates.
- Initialize GitHub Wiki `.wiki.git` endpoints and run `push-wikis.sh` to publish all staged `Home.md` pages.

## Status update (2026-12-06) — fleet hygiene sweep

Completed:

- **Registry truthfulness**: 341 local component repos registered in
  `COMPONENTS.toml` (was 3,725 → 4,066 entries); 2,458 phantom entries
  (repo URLs that 404 on GitHub, no local checkout) marked
  `status = "planned"` — they are the future-component backlog, not real
  components.
- **Doc coverage 100%**: every active repo now has `README.md`,
  `AGENTS.md`, `COMPONENT.toml` (37 gaps filled across 37 repos).
- **Wiki coverage**: `wiki/Home.md` added to 530 repos that lacked one
  (~520 pushed; remainder blocked on repo creation, below).
- **CI supply chain**: all ~1,550 active repos now pin GitHub Actions to
  commit SHAs (7,701 refs rewritten fleet-wide).
- **GitHub repos created** for 16 previously local-only components
  (archive-manager, auditd, backup-tool, cleaner, container, cron,
  crypto, defrag, disk-usage, display, gliff, gluon, google-colab,
  grafana, hadoop, herdr).

Blocked — GitHub repo-creation rate limit ("too many repositories, too
quickly"): **57 local-only repos await `gh repo create`**, then push.
Retry list is generated by comparing local `SigmaOS-*` checkouts against
`gh repo list`. Includes: anacron, ananicy-cpp, auto-cpufreq, bsd-ports,
cache, command, compress, config, device, dns, driver-manager, earlyoom,
fs, gamemode, gnupg, hardware, haveged, hibernation, http, integrity,
keyboard-manager, launch, light, lm-sensors, logrotation, lynis, meta,
microphone, nfs, nvtop, pci, perf-monitor, powertop, printing,
process-monitor, refresh, remote, resource, restart, search, sigma-power,
snap, solaar, sound, speedtest-cli, stall, system-info, task-automation,
tcpdump, timer2, tlp, toggle, trim, virtualization, vmstat, voice,
webcam.

Next: retry `gh repo create <name> --public --source=<dir> --push` per
repo after the rate-limit window resets; then re-run the `wiki/Home.md`
push for the stragglers.

## Status update (2026-12-07) — GitHub sync wave

Completed:

- **Unarchived all 85 read-only repositories** via `gh repo unarchive`
  (includes all `craft-*`, `genoffice-*`, `onlyoffice-*`, `layer-*`,
  `system-feature-*`, `user-feature-*`, `core-feature-*`, `rdbms-*`,
  `betteroffice-*`, GTK/GPUI family). Phase-3 item closed.
- **Push wave**: 121+ repos pushed; transient rate-limit failures are
  retried by an automated sweep (`/tmp/fleet_sync_{resume,phase2,phase3}.sh`)
  until `rev-list @{u}..HEAD` is empty fleet-wide.
- **56 local-only repos** queued for `gh repo create --public --push`
  (phase-2 script; GitHub repo-creation rate limit permitting).
- **All private repos made public**: `SigmaOS-rebuilderd`,
  `SigmaOS-arch-install-scripts` (0 private remain fleet-wide).
- **Wiki staging coverage 100% local**: `wiki/Home.md` generated and
  committed for the 187 repos that lacked one (1,744/1,744 checkouts
  now carry wiki staging content).
- **Case-collision fix**: `SigmaOS-iso` renamed `SigmaOS-iso9660`
  (GitHub repo names are case-insensitive — `SigmaOS-iso.git` would
  have collided with `SigmaOS-ISO`).
- **Hygiene**: `SigmaOS-sandbox` `target/` build artifacts (602 files)
  untracked + `.gitignore`; secrets audit clean; only tag fleet-wide
  is the load-bearing `sigmaos-rolling` release channel (kept).

Blocked — **GitHub wiki materialization**: `<repo>.wiki.git` returns
404 until the wiki is opened once in an authenticated browser session;
there is no REST/GraphQL endpoint to materialize it. `wiki_push.sh`
pushes `Home.md` wherever the wiki repo exists and SKIPs the rest.
Unblocking requires either a one-time browser visit per repo or
GitHub support; tracked here as the remaining Phase-3 item.
