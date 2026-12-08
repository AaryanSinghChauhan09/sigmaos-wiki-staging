# SigmaOS → Debian / Manjaro / EndeavourOS Gap-Closing Plan

**Objective:** Close the gap between `AaryanSinghChauhan09/SigmaOS` and
mainstream ready-to-use distributions by adopting the proven patterns of:

- **Debian** — guided installer, stable release cadence, signed ISOs, security
  process, handbook-style docs.
- **Manjaro** — curated binary overlay repo, branch model (stable/unstable),
  GUI-first UX (Add/Remove Software, kernel manager, updater), auto-mirrors.
- **EndeavourOS** — near-upstream Arch base, minimal curated footprint,
  AUR-first by default, transparent package inventory.

**Target model:** EndeavourOS's package base + Manjaro's GUI layer + Debian's
release and integrity process.

**Constraint:** Follow AGENTS.md — GPL-3.0-or-later · No `unsafe` Rust · No
hardcoded secrets · `cargo build`, `cargo test`, `cargo clippy -- -D warnings`,
`cargo fmt --check` clean · Single `main` branch; feature branches only for
work needing tests, merged after tests pass · Docs live in the GitHub Wiki;
`docs/` minimal staging content · SOLID, DRY, KISS, YAGNI; fail-fast errors;
secure defaults · Component manifest: `COMPONENT.toml`.

---

## 1. Current baseline (evidence from repo)

| Item | Value |
|------|-------|
| Component (cwd) | `sigmaos-dhcp-client` (`COMPONENT.toml`, `Cargo.toml`) |
| License | GPL-3.0-or-later |
| ISO repo | `sigmaos-repos/SigmaOS-ISO` (Arch-based live ISO) |
| Desktop | Hyprland (Wayland) + waybar/foot/thunar/pipewire |
| System tools | `sigmaos-install`, `sigmaos-update`, `sigmaos-snapshot`, `sigmaos-secureboot`, `sigmaos-doctor`, `sigmaos-welcome`, `sigmaos-pm` |
| Package manager wrappers | `sigmaos-apt`, `sigmaos-pacman`, etc. dispatched via `sigmaos-pm` (`sigmaos-work/PLAN_GAP_CLOSING.md`) |
| Component ecosystem | ~1600 component dirs under `sigmaos-work/` |
| Snapshots | Btrfs hook `90-sigmaos-snapshot.hook` + `sigmaos-rollback-*` |
| Tests | `tests/test_pm.sh`, `tests/test_profile.sh`; `iso-test/` exists |
| Gaps already documented | `SIGMAOS_ARCH_GAP_PLAN.md`, `SIGMAOS_ARCH_GAP_PLAN_NEW.md`, `SIGMAOS_OMARCHY_GAP_PLAN.md`, `SIGMAOS_READY_TO_USE_PLAN.md`, `sigmaos-work/PLAN_GAP_CLOSING.md` |

This plan does not repeat those; it is the **distribution-readiness plan**:
what it takes for SigmaOS to be installable, updatable, and trustworthy like
Debian/Manjaro/EndeavourOS.

---

## 2. Phase 0 — Repo & governance (week 1)

**Goal:** one canonical, CI-gated, legally clean main repo.

| # | Step | Details |
|---|------|---------|
| 0.1 | Consolidate the canonical repo | Ensure `github.com/AaryanSinghChauhan09/SigmaOS` is the single source of truth. Decide monorepo vs. org-of-repos for the ~1600 `sigmaos-work/` components; do not leave them untracked. |
| 0.2 | CI gate | GitHub Actions running `cargo build`, `cargo test`, `cargo clippy -- -D warnings`, `cargo fmt --check`, plus a grep scan forbidding `unsafe` and hardcoded secrets. |
| 0.3 | Legal/community files | `LICENSE` (GPL-3.0-or-later), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` in the main repo. |
| 0.4 | Issue tracker hygiene | GitHub Issues with severity labels (critical/major/minor) as the bug tracker. |

**Exit criteria:** every push to `main` is CI-green; a stranger can file a bug.

---

## 3. Phase 1 — Package base: EndeavourOS model (weeks 1–4)

**Goal:** stay near-upstream Arch; divergence lives only in a signed SigmaOS
overlay. AUR works out of the box.

| # | Step | Details |
|---|------|---------|
| 1.1 | Near-upstream policy | No patched Arch packages. SigmaOS ships only its own packages (`sigmaos-*` tools, Hyprland configs, themes, `sigmaos-keyring`) in an overlay repo. This avoids Manjaro's held-back-update breakage. |
| 1.2 | `repo.sigmaos` overlay repo | Build/sign/publish a binary repo (pacman repo-add + `repo-add`/`repose`); distribute the signing key via a `sigmaos-keyring` package installed on the ISO. |
| 1.3 | AUR-first defaults | Ship `yay` (or `paru`) + `base-devel` on the ISO; wire `sigmaos-pm`/`sigmaos-pacman` so AUR installs go through the wrapper. |
| 1.4 | Branch model, simplified | Two channels for the **overlay only**: `stable` (snapshot-tested) and `unstable` (rolling). Arch packages stay rolling — no Manjaro-style mirror branching. |
| 1.5 | `sigmaos-base` meta-package | Documents the minimal SigmaOS base vs. Arch `base`; enables transparency/audit (`pacman -Qi`, comm-based diff docs). |
| 1.6 | Pin/HoldPkg policy | Document every pin in `iso.pacman.conf` with a reason and review date. |

**Exit criteria:** `pacman -Syu` pulls SigmaOS overlay + Arch cleanly; `yay` installs an AUR package; stable channel reproducible.

---

## 4. Phase 2 — Installer: Debian model (weeks 3–8)

**Goal:** a guided installer a non-technical user can complete.

| # | Step | Details |
|---|------|---------|
| 2.1 | Adopt Calamares | Port `sigmaos-install` logic into Calamares modules (Debian/Ubuntu/Mint/Manjaro all use it). Support guided + manual partitioning, LVM, Btrfs, UEFI + BIOS, optional LUKS, user creation, locale. |
| 2.2 | Btrfs snapshot integration | Calamares post-install hook creates the initial snapshot so `sigmaos-snapshot`/`sigmaos-rollback-*` work from first boot (hook `90-sigmaos-snapshot.hook` already exists). |
| 2.3 | First-boot wizard | Language, keyboard, timezone, user account — for users who skip Calamares customization. |
| 2.4 | Live-session parity | ISO boots to "Try SigmaOS" behaving identically to an installed system (Debian live-build standard). |

**Exit criteria:** clean install from ISO to bootable desktop in < 15 min, no terminal required; rollback works after first update.

---

## 5. Phase 3 — Desktop & GUI layer: Manjaro model (weeks 6–12)

**Goal:** GUI-first UX; one polished default session.

| # | Step | Details |
|---|------|---------|
| 3.1 | Flagship session decision | Keep Hyprland as the differentiator with a beginner-friendly preset; add one traditional session (KDE Plasma) for stacked-window users. |
| 3.2 | `sigmaos-software` GUI | Manjaro Add/Remove Software equivalent: search/install/remove over `pacman`/`yay` (Qt or WebKitGTK frontend). |
| 3.3 | `sigmaos-settings` GUI | Network, sound (PipeWire), displays, appearance, power — extend existing `sigmaos-network-config` etc. with GUI frontends. |
| 3.4 | `sigmaos-kernel-manager` | List/install/remove kernels from repos (Manjaro ships this; kernel COMPONENT.tomls already exist). |
| 3.5 | `sigmaos-update` GUI mode | Tray icon, background checks, changelog display, notifications. |
| 3.6 | First-boot defaults | Mirror auto-speed-test, correct `multilib`, sane pacman.conf, locale/fontconfig, working suspend/brightness/audio out of the box. |
| 3.7 | Firmware/media | Enable `linux-firmware`, `sof-firmware`, media codecs, optional proprietary NVIDIA driver package; document clearly. |

**Exit criteria:** a GNOME/Mint-comfortable user can install software, change Wi-Fi, update, and change themes without the terminal.

---

## 6. Phase 4 — Updates & security: Debian model (weeks 10–14)

**Goal:** trustworthy, low-maintenance update story.

| # | Step | Details |
|---|------|---------|
| 4.1 | Security process | `sigmaos-security` contact, embargo policy, lightweight security tracker (wiki page of open CVEs vs. shipped packages). |
| 4.2 | Unattended security updates | systemd timer running `sigmaos-update --security-only`, snapshot-before-update via existing Btrfs hook (the `unattended-upgrades` equivalent). |
| 4.3 | Release cadence | Fixed quarterly point releases `SigmaOS YY.MM` + rolling `unstable` channel; define support window per release. |

**Exit criteria:** security updates apply automatically with snapshot safety net; release schedule published.

---

## 7. Phase 5 — Docs, testing, trust (weeks 12–16)

**Goal:** distributable, supportable OS.

| # | Step | Details |
|---|------|---------|
| 5.1 | Handbook in GitHub Wiki | Install guide, FAQ, hardware notes, "coming from Debian/Ubuntu?" migration page. `docs/` stays minimal staging per AGENTS.md. |
| 5.2 | Signed ISOs + reproducible builds | GPG-sign ISOs, publish checksums; replace manual `work/iso-work/` with a `mkarchiso` profile built from git (also closes the Arch-side gap). |
| 5.3 | VM ISO test in CI | Extend `sigmaos-work/iso-test/`: boot ISO, install in VM, smoke-test `sigmaos-pm`, update, snapshot/rollback. |
| 5.4 | Community plumbing | GitHub Discussions/forum, contributors' guide for packaging SigmaOS tools as PKGBUILDs (EndeavourOS open-packaging culture). |

**Exit criteria:** signed, reproducible ISO published; CI proves install+update+rollback; docs answer the top-20 user questions.

---

## 8. Sequencing & dependencies

```
Phase 0 (repo/CI) ──► Phase 1 (package base) ──► Phase 2 (installer)
                                              └──► Phase 3 (GUI layer)
Phase 2 + 3 ──► Phase 4 (updates/security) ──► Phase 5 (docs/tests/trust)
```

- Phase 0 blocks everything.
- Phase 2 (installer) is the **single highest-leverage item** — the difference
  between a demo ISO and a Mint/Debian-class OS.
- Phases 3 and 4 can overlap once the installer lands.
- Phase 5 items (signing, reproducible builds) can start in parallel from
  Phase 1 since they depend on the overlay repo.

## 9. Explicit non-goals

- No fork of Arch packages (EndeavourOS rule).
- No Debian/`apt` rebase unless Debian parity becomes a hard requirement
  (see `SIGMAOS_READY_TO_USE_PLAN.md` strategic decision); the `sigmaos-apt`
  wrapper remains for running SigmaOS tools on Debian hosts.
- No forced convergence with Omarchy theming beyond what's already planned in
  `SIGMAOS_OMARCHY_GAP_PLAN.md`.

## 10. First concrete actions

1. Verify `sigmaos-pm` dispatch works end-to-end (`tests/test_pm.sh`).
2. Scaffold `repo.sigmaos` overlay repo layout + signing key generation doc.
3. Draft Calamares module config reusing `sigmaos-install` partitioning logic.
4. Add the CI workflow enforcing the AGENTS.md build/test gate.

## Status update (working notes)

Landed or verified since the plan was written:

- Phase 0: GPL-3.0 LICENSE, CONTRIBUTING/CODE_OF_CONDUCT/SECURITY.md,
  CI unsafe-code gate (SigmaOS-changelog `388d191`); severity labels;
  GitHub Discussions enabled on SigmaOS + SigmaOS-pkgs; release policy
  doc (`docs/release-policy.md`, `ddaaa49`).
- Phase 1: `sigmaos-pm` portability fixed; `repo.sigmaos` scaffolded and
  superseded by the canonical `SigmaOS-pkgs` overlay
  (`pkgs.sigmaos.org/<edge|rc|stable>`); calamares + sigmaos-calamares
  recipes ported; sigmaos-keyring recipe fixed; HoldPkg policy doc;
  `sigmaos-base` meta-package exists; `sigmaos-pkg-diff` audit tool.
- Phase 2: Calamares config package built and verified; first-boot
  provisioning already existed (`sigmaos-provision-owner` +
  `setup-form.sh`); `sigmaos-first-boot` Rust wizard + `sigmaos-setup-wizard`
  PKGBUILD recipe added; Btrfs snapshot hooks predate the plan.
- Phase 3: `sigmaos-software`, `sigmaos-settings`, `sigmaos-kernel-manager`,
  `sigmaos-updater` (+`--status` for the existing `sigmaos.system-update`
  bar widget), `sigmaos-sources` shipped as gum TUIs with menu entries;
  `reflector` added to sigmaos-base; multilib/firmware/media verified.
- Phase 4: `SECURITY.md` complete; `sigmaos-security-update` + weekly
  systemd timer with snapper snapshot; `docs/release-policy.md` covers
  cadence + rollback.
- Phase 5: install-test.yml KVM ISO CI already comprehensive;
  `sigmaos-iso-sign` + sha256 sidecars; mirror-snapshot recording added
  for reproducible rebuilds (`plans/reproducible-iso.md`); 50-locale
  i18n tree; wiki already populated; handbook staging docs in `docs/`.

Blocked on maintainer decisions:

- The fleet-wide omarchy→sigmaos rename (3374-file diff in
  SigmaOS-userland, audited clean, uncommitted) needs coordinated
  PKGBUILD/install-target changes before it can land.
- `/usr/share/omarchy` vs `/usr/share/sigmaos` userland path migration.
- Fleet-wide `omarchy-*` pkgname migration (owners.json rules).
- GPG key custody for ISO/repo signing; Discourse/mailing-list infra.
- KDE Plasma secondary-session decision gate.
