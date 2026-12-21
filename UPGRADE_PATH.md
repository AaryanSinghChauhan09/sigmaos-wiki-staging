# SigmaOS Upgrade Path

How installed systems move between SigmaOS states, per release track.
This is the user/administrator-facing contract; component-level
mechanics live in each repo's wiki (`SigmaOS-update-system`,
`SigmaOS-pockets`, `SigmaOS-pkgs-deb`, `SigmaOS-mirror`).

## Two tracks, two models

SigmaOS ships two base tracks with deliberately different upgrade
semantics (see `Release-Policy.md` for the release model):

| Track | Base | Upgrade model |
|---|---|---|
| Arch (`sigmaos-rolling`) | Rolling Arch | Continuously current; no version pinning of base packages (EndeavourOS rule). SigmaOS divergence lives only in the signed overlay repo. |
| Debian (`sigmaos-debian-rolling`) | Debian trixie | Pocketed apt repositories (`trixie-sigmaos`, `trixie-sigmaos-security`) with dated snapshot pinning available. |

## Arch track

- `sigmaos-update` syncs the pacman database and the SigmaOS overlay;
  `sigmaos-security-update` applies security-pocket fixes.
- Channels (`stable`/`beta`/`nightly` + `security`) map to overlay
  pockets — see `SigmaOS-update-system` `wiki/Channels.md`.
- **Rollback:** `sigmaos-update`/`sigmaos-security-update` take a
  Snapper snapshot on Btrfs installs before mutating; restore via
  `sigmaos-snapshot restore` / `snapper rollback`. Bad overlay
  releases are fixed by republishing the `stable` branch from the
  last green tag — clients converge on next sync.
- **No pinning:** base Arch packages are never held back; the overlay
  is the only SigmaOS-controlled surface.

## Debian track

- **Repositories:** `SigmaOS-pkgs-deb` publishes `trixie-sigmaos`
  (main) and `trixie-sigmaos-security` (security-only) via reprepro
  with GPG-signed `InRelease`, served over HTTPS. Clients point apt at
  `SIGMAOS_DEB_REPO_URL`.
- **Point releases / snapshot pinning:** the Debian live image pins
  the Debian snapshot via `SigmaOS-ISO/iso/debian-live/auto/
  snapshot.env` (`SIGMAOS_DEBIAN_SNAPSHOT`, default a dated
  `YYYYMMDDTHHMMSSZ`). Installed systems can pin the same way — the
  snapshot date selects the archive state for bootstrap, chroot,
  binary, security, and installer mirrors (`snapshot.debian.org`
  semantics). SigmaOS overlay packages follow the pocket model in
  `SigmaOS-pockets` (stable/testing/unstable + security).
- **Unattended upgrades:** the live image ships `unattended-upgrades`
  configured for the security pocket — security fixes install
  automatically; everything else waits for explicit `apt`/
  `sigmaos-update` action (Debian default-deny posture).
- **Changelog integrity:** `sigmaos-changelog render-debian` emits
  `debian/changelog`-format entries; `SigmaOS-pkgs-deb` builders
  generate `changelog.Debian.gz` for every `.deb`, so `apt`/`dpkg`
  changelog tooling (`apt-listchanges`, `dpkg-parsechangelog`
  consumers) works unmodified.
- **Downgrades:** `SigmaOS-downgrade` + pocket history — installing
  `pkg=version` from an older pocket entry is supported by the
  solver; see `SigmaOS-pkg-solver`/`SigmaOS-pockets` wikis.

## What is NOT yet true (agent-relevant gaps)

These are planned, not shipped — do not document or script against
them as working:

- **Phased updates** — Debian's percentage-based staged rollout; no
  `phased` handling in `SigmaOS-pockets`/`SigmaOS-update-system` yet.
  Plan: `WAVE2_DISTRIBUTION_GAPS.md` §1.
- **Dated snapshot repositories** — browsing/installing SigmaOS
  overlay packages as of a past date; `SigmaOS-mirror` has
  stage/promote but no snapshot format yet. Plan: §2.
- **Kernel-vs-regular update lanes** — Mint-style separate kernel
  update lane; `linux-sigmaos*` currently flows through the regular
  candidate set. Plan: §3.
- **CVE→installed-package status** — debsecan-style "which installed
  packages are vulnerable" report; `SigmaOS-security-audit` records
  CVEs but does not yet map them onto shipped `.deb` versions per
  pocket. Plan: §4.

## Verification hooks

- Debian track end-to-end: `debian-installer-e2e` (unattended install
  → verify → installed-system boot, run 50739144257 green) and
  `debian-live-build` workflows in `SigmaOS-ISO`.
- Overlay integrity: `SigmaOS-pkgs-deb` `publish-deb.sh` dry-run
  tests + reprepro `check` on the rendered repo.
- Package-level truth: every `scripts/build-deb.sh` repo stays
  lintian-clean (fleet sweep 2026-12; keep green).
