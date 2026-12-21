# SigmaOS — Remaining Work & Next Steps

> Single authoritative backlog for contributors and AI agents. Ordered by
> release impact (Debian/Mint-style release criteria first, then parity
> sweeps, then breadth). Each item names the owning repo and the
> verification command — pick the top unchecked item and work it.
>
> Last refreshed: 2026-12-21. Regenerate rather than append; mark items
> done by deleting them and noting the evidence in `Development-Log`.

## How to use this page

1. Take the first unchecked item in the highest priority section.
2. Work in the named `SigmaOS-*` repo on `main` (feature branch only if
   tests are needed; merge after green).
3. Run that repo's gates before committing: `cargo build`, `cargo test`,
   `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check`
   (or the repo's documented equivalents).
4. For parity items, differential-test against the real upstream binary —
   stdout/stderr/rc and generated artifacts must be byte-identical.
5. Log the result in `Development-Log.md` and update this page.

---

## P0 — Debian-track release gates

The Debian edition is the next shippable artifact. Gate order follows
`SigmaOS-meta/STATUS.md` ("Debian-edition readiness"):

- [x] **ISO installer e2e green** — PASSED 2026-12-21, run 50739144257
      (`debian-installer-e2e` workflow_dispatch on `main`, 38m):
      unattended install → filesystem verify → installed-system boot.
- [ ] **Overlay repo live** — `SigmaOS-pkgs-deb` publishes `trixie-sigmaos`
      + `-security` via reprepro with GPG-signed `InRelease`, served over
      HTTPS and referenced by `SIGMAOS_DEB_REPO_URL`.
- [ ] **GPG custody + reproducibility** — release/signing keys held by
      maintainers (not CI secrets alone); reproducible double-build
      SHA-256 match verified.
- [ ] **`.deb` lintian sweep stays green** — every `scripts/build-deb.sh`
      repo passes lintian (changelog, conffiles, stripped binaries,
      copyright `License-Reference`). Fleet sweep done 2026-12; keep it
      green as components change.
- [x] **Upgrade path documented** — `UPGRADE_PATH.md` (2026-12-21):
      per-track upgrade models, Debian pocket/snapshot pinning,
      unattended-upgrades security origin, changelog pipeline; remaining
      mechanism gaps linked to `WAVE2_DISTRIBUTION_GAPS.md`.
- [x] **Arch-track ISO rebuild** — DONE: `build-iso.yml` run
      50652451618 (2026-12-20, `build_archiso.sh --docker` on `main`
      post-boot-fixes) succeeded; `boot-smoke.yml` run 50655975017
      QEMU-verified BIOS+UEFI green.
- [ ] **Secure Boot signing** — sign the live ISO's `efiboot.img` with the
      release key (blocked on key custody, see above).

## P1 — Debian userland parity sweep (active)

Faithful ports of Debian tools, differential-verified against the real
binaries. Reusable ports already exist for `Dpkg::Control`/`Deps`/
`Checksums`/`File::Find`/perl-`$!` semantics across the verified set —
copy the patterns, don't reinvent.

**Verified vs upstream (18 components, byte-identical differential
harnesses):**

| Component | Reference | Scenarios |
|---|---|---|
| dpkg-architecture | dpkg-architecture 1.22.6 | 375/375 |
| dpkg-buildapi | dpkg-buildapi 1.22.6 | 265/265 |
| dpkg-buildflags | dpkg-buildflags 1.22.6 | 100/100 + 375 env/table cases |
| dpkg-buildtree | dpkg-buildtree | verified |
| dpkg-checkbuilddeps | dpkg-checkbuilddeps | 185/185 |
| dpkg-deb | dpkg-deb 1.22.6 | verified |
| dpkg-distaddfile | dpkg-distaddfile | 22/22 |
| dpkg-divert | dpkg-divert | verified |
| dpkg-gencontrol | dpkg-gencontrol | verified |
| dpkg-name | dpkg-name | verified |
| dpkg-realpath | dpkg-realpath | 51/51 |
| dpkg-repack | dpkg-repack 1.52 | 113/114 (only `--version` branding) |
| dpkg-scanpackages | dpkg-scanpackages 1.22.6 | ~200 scenarios |
| dpkg-scansources | dpkg-scansources 1.22.6 | 118/118 |
| dpkg-split | dpkg-split 1.22.6 | ~180 scenarios |
| dpkg-statoverride | dpkg-statoverride | verified |
| dpkg-trigger | dpkg-trigger | verified |
| dpkg-vendor | dpkg-vendor | 37/37 |

**Remaining queue** (pick in this order — smallest/most self-contained
first; reuse sibling port patterns):

- [ ] `SigmaOS-dpkg-genbuilddeps` — no upstream binary on this host;
      verify against Debian source semantics.
- [ ] `SigmaOS-dpkg-md5sums` — same, no installed reference; may need
      `dpkg-genchanges`-era fixtures.
- [ ] `SigmaOS-dpkg-shlibs` — no installed reference.
- [ ] `SigmaOS-dpkg-maintscript-helper` — real binary exists; 1195 LOC
      already, needs differential pass.
- [ ] `SigmaOS-dpkg-mergechangelogs` — 1665 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-genchanges` — 1197 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-gensymbols` — 746 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-buildpackage` — 623 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-source` — 872 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-scan` — 884 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-parsechangelog` — 3776 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-query` — 5227 LOC exists; needs pass (largest).
- [ ] `SigmaOS-dpkg-shlibdeps` — 2443 LOC exists; needs pass.
- [ ] `SigmaOS-dpkg-genbuildinfo` — 2774 LOC exists; needs pass.

**apt family audit (2026-12-21 sweep)** — 26 `SigmaOS-apt-*`/`SigmaOS-aptdaemon`
repos exist (365–3,652 src LOC each, all with unit tests). None has an
upstream differential harness yet — `apt-cacher` and `apt-rdepends` ship
the only harness-like test dirs. `apt-sortpkgs` (3,652 LOC) and `apt`
(1,310 LOC) are the largest/most complete ports. Next step: pick the
apt tools that shadow real Debian binaries (`apt-get`, `apt-cache`,
`apt-mark`, `apt-sortpkgs`) and build byte-identical differential
harnesses against the installed tools, reusing the dpkg port patterns.

## P2 — Fleet breadth

- [ ] **Tests** — repos without `tests/` or with thin coverage; prioritize
      components on the Debian-track release path (ISO, pkgs-deb,
      changelog, live-installer).
- [ ] **`.deb` overlay completeness** — every shipped component needs a
      working `scripts/build-deb.sh` producing a lintian-clean package.
- [ ] **Component `.wiki.git` bootstrap** — per-repo wiki git repos are
      uninitialized fleet-wide; requires one-time GitHub web-UI wiki
      creation per repo (maintainer action). Verified 2026-12-21: even the
      connector repo's own wiki (`SigmaOS.wiki.git`, 6,500+ pages pushed)
      only partially serves — `Component-*`, `Components`, `CATEGORIES`,
      `Competitor-*`, `Agent-*`, `Architecture` pages resolve, but
      `SigmaOS-*` hand pages, `Fleet-Status`, `development-guidelines`,
      `contributing`, `boot-loader`, `build-system` all redirect to the
      wiki home. Opening the Wiki tab once in the web UI while logged in
      is the known fix (GitHub lazy-materialises wikis); until then,
      treat `sigmaos-wiki-staging` + repo `docs/` as canonical.
- [ ] **Cross-compilation** — `SigmaOS-build-system` targets exist;
      verify multi-arch package builds on the Debian track.
- [ ] **Driver model** — plug-and-play driver architecture (long-term;
      see `FUTURE_LINUX_BSD_PLAN`).

## P3 — Long-term / research

- Game engines (Unity/Unreal/Godot integration), specialized creative
  tools, enterprise/BI tooling, IDE/debugger/profiler suite — see
  `FUTURE_COMPONENT_PLAN` and `FUTURE_LINUX_BSD_PLAN`.
- `sigpkg` and the custom microkernel remain research tracks — never the
  host package authority or shipped kernel.

## Superseded notes (2026-12-02 archive)

Earlier items already resolved: GitHub account transfer, `oma-*` repo
cleanup (13 deleted), empty-shell archival (6), rate-limit push backlog,
`tools-sigmaos.sh` fleet interconnect, LICENSE/AGENTS/COMPONENT.toml
boilerplate rollout, system-profile fallback resolution, mirror ranking,
single-`main` branch hygiene. See `Development-Log-Archive` for detail.
