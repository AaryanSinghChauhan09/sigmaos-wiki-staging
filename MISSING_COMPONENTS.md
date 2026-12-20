# Missing Components Status

> **Dated snapshot (Wave 2/3 era).** Several "missing" entries below have since shipped: `SigmaOS-theme` now has a live repository, and the installer entry point is `SigmaOS-live-installer` (there is no `SigmaOS-installer` repo). For current component status see the generated [Components](Components.md) index and each component's `Component-*` page.

## Wave 2 Core System Components — ✅ ALL IMPLEMENTED

The following 11 components received focused improvement in Wave 2 and are now fully implemented:

| Component | GitHub | Status |
|---|---|---|
| SigmaOS-first-boot | https://github.com/AaryanSinghChauhan09/SigmaOS-first-boot | ✅ Implemented |
| SigmaOS-repo | https://github.com/AaryanSinghChauhan09/SigmaOS-repo | ✅ Implemented |
| SigmaOS-ISO | https://github.com/AaryanSinghChauhan09/SigmaOS-ISO | ✅ Implemented |
| SigmaOS-mirror | https://github.com/AaryanSinghChauhan09/SigmaOS-mirror | ✅ Implemented |
| SigmaOS-config-system | https://github.com/AaryanSinghChauhan09/SigmaOS-config-system | ✅ Implemented |
| SigmaOS-update-system | https://github.com/AaryanSinghChauhan09/SigmaOS-update-system | ✅ Implemented |
| SigmaOS-arch-system-optimizer | https://github.com/AaryanSinghChauhan09/SigmaOS-arch-system-optimizer | ✅ Implemented |
| SigmaOS-build-system | https://github.com/AaryanSinghChauhan09/SigmaOS-build-system | ✅ Implemented |
| SigmaOS-devscripts | https://github.com/AaryanSinghChauhan09/SigmaOS-devscripts | ✅ Implemented |
| SigmaOS-kernel | https://github.com/AaryanSinghChauhan09/SigmaOS-kernel | ✅ Implemented |
| SigmaOS-desktop | https://github.com/AaryanSinghChauhan09/SigmaOS-desktop | ✅ Implemented |

---

## Genuinely Unimplemented Components

These components are referenced in existing code, COMPONENT.toml files, or design documents but do not yet have implemented repositories.

### Desktop Experience Layer (Phase 3 — Planned)

| Component | Why Needed | Priority |
|---|---|---|
| SigmaOS-display-server | X11/Wayland display server abstraction and session management | High |
| SigmaOS-wayland-compositor | Standalone Wayland compositor layer (Hyprland configuration and extensions) | High |
| SigmaOS-desktop-environment | Full desktop environment integration (panel, file manager, settings) | High |
| SigmaOS-app-launcher | Application launcher with search, frecency ranking, and plugin support | Medium |
| SigmaOS-system-settings | GUI settings center (display, audio, network, users, appearance) | Medium |

### Installer & Provisioning (Phase 3 — Planned)

| Component | Why Needed | Priority |
|---|---|---|
| SigmaOS-installer | Guided disk partitioning and system installation (referenced in first-boot COMPONENT.toml) | High |
| SigmaOS-theme | System-wide theme package consumed by first-boot and desktop (referenced in first-boot COMPONENT.toml) | Medium |
| SigmaOS-systemd-firstboot | systemd-firstboot integration layer (consolidation target named in first-boot COMPONENT.toml) | Low |

### Repository Infrastructure (Planned)

| Component | Why Needed | Priority |
|---|---|---|
| SigmaOS-pkgs | Successor to SigmaOS-repo for managed package sets (referenced in SigmaOS-repo COMPONENT.toml) | Low |

---

## Repository Creation Backlog (Wiki-Ready, Repo Pending)

The following components have staged Wiki pages in this repository but their GitHub repositories have not been created yet due to API rate limits:

- `ultralight`, `wails`, `waydroid`, `webview`, `wxpython`, `wxwidgets`

An additional 50+ components are in the same state (Wiki pages ready, repositories pending).

---

## Notes

- All 11 Wave 2 components are implemented and their GitHub repositories are live.
- Phase 3 desktop experience components are the next implementation priority.
- SigmaOS-installer and SigmaOS-theme are referenced by existing code but have no implementations yet.
- All Wiki pages for unimplemented components are staged in this repository until their repos go live.
