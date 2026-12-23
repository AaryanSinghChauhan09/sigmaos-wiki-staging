# SigmaOS — Remaining Work & Next Steps

> Single authoritative backlog for contributors and AI agents. Ordered by
> release impact (Debian/Mint-style release criteria first, then parity
> sweeps, then breadth). Each item names the owning repo and the
> verification command — pick the top unchecked item and work it.
>
> Last refreshed: 2026-12-23. Regenerate rather than append; mark items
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
- [~] **Overlay repo live** — `SigmaOS-pkgs-deb` publishes `trixie-sigmaos`
      via reprepro to GitHub Pages
      (`https://aaryansinghchauhan09.github.io/SigmaOS-pkgs-deb/`, verified
      apt-consumable, run `51041204229`); `SIGMAOS_DEB_REPO_URL` set.
      Remaining: GPG-signed `InRelease` once key custody lands.
- [ ] **GPG custody** — release/signing keys held by maintainers (not CI
      secrets alone). Runbook: `SigmaOS-pkgs-deb/wiki/pkgs-deb_Wiki.md`.
      ~~reproducible double-build SHA-256 match~~ — VERIFIED 2026-12-22,
      run `51010218156` byte-identical.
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

**Verified vs upstream (22 components, byte-identical differential
harnesses):**

| Component | Reference | Scenarios |
|---|---|---|
| dpkg-architecture | dpkg-architecture 1.22.6 | 375/375 |
| dpkg-buildapi | dpkg-buildapi 1.22.6 | 265/265 |
| dpkg-buildflags | dpkg-buildflags 1.22.6 | 100/100 + 375 env/table cases |
| dpkg-buildpackage | dpkg-buildpackage 1.22.6 | 60/60 |
| dpkg-buildtree | dpkg-buildtree | verified |
| dpkg-checkbuilddeps | dpkg-checkbuilddeps | 185/185 |
| dpkg-deb | dpkg-deb 1.22.6 | verified |
| dpkg-distaddfile | dpkg-distaddfile | 22/22 |
| dpkg-divert | dpkg-divert | verified |
| dpkg-gencontrol | dpkg-gencontrol | verified |
| dpkg-maintscript-helper | dpkg-maintscript-helper 1.22.6 | 103/103 |
| dpkg-mergechangelogs | dpkg-mergechangelogs 1.22.6 | 60/60 |
| dpkg-genchanges | dpkg-genchanges 1.22.6 | 75/75 |
| dpkg-gensymbols | dpkg-gensymbols 1.22.6 | 82/82 |
| dpkg-name | dpkg-name | verified |
| dpkg-realpath | dpkg-realpath | 51/51 |
| dpkg-repack | dpkg-repack 1.52 | 113/114 (only `--version` branding) |
| dpkg-scanpackages | dpkg-scanpackages 1.22.6 | ~200 scenarios |
| dpkg-scansources | dpkg-scansources 1.22.6 | 118/118 |
| dpkg-split | dpkg-split 1.22.6 | ~180 scenarios |
| dpkg-statoverride | dpkg-statoverride | verified |
| dpkg-trigger | dpkg-trigger | verified |
| dpkg-vendor | dpkg-vendor | 37/37 |
| apt-config | apt-config 2.8.4 | ~90 scenarios byte-identical |
| apt-extracttemplates | apt-extracttemplates 2.8.4 | ~30 scenarios byte-identical |
| dpkg-parsechangelog | dpkg-parsechangelog 1.22.6 | 14,088 comparisons byte-identical |
| dpkg-query | dpkg-query 1.22.6 | 496/504 (only --version branding) |
| dpkg-source | dpkg-source 1.22.6 | 26/27 CLI + byte-identical -b/-x artifacts |

**Remaining queue** (pick in this order — smallest/most self-contained
first; reuse sibling port patterns):

- [ ] `SigmaOS-dpkg-genbuilddeps` — no upstream binary on this host;
      verify against Debian source semantics.
- [ ] `SigmaOS-dpkg-md5sums` — same, no installed reference; may need
      `dpkg-genchanges`-era fixtures.
- [ ] `SigmaOS-dpkg-shlibs` — no installed reference.
- [x] `SigmaOS-dpkg-source` — DONE 2026-12-23: faithful port of
      dpkg-source 1.22.6 (full module chain + perl `$!`/`$?`/`$@`
      exit-status model); 26/27 CLI scenarios byte-identical (sole diff
      = tempfile-name readdir nondeterminism), `-b` artifacts
      byte-identical for 1.0/3.0-native/3.0-quilt, `-x` .dsc trees+streams
      identical.
- [x] `SigmaOS-dpkg-scan` — DONE 2026-12-23: delegates to the verified `dpkg-scanpackages`/`dpkg-scansources` ports; native `.deb` control library retained for `dpkg-name`/`dpkg-vendor`.
- [x] `SigmaOS-dpkg-parsechangelog` — DONE 2026-12-23: 14,088 comparisons byte-identical vs dpkg-parsechangelog 1.22.6 (2,348 real changelogs x 6 option sets) + edge cases; known edges: `--distribution` SigmaOS extension, non-UTF-8 body passthrough.
- [x] `SigmaOS-dpkg-query` — DONE: 496/504 differential vs dpkg-query 1.22.6, sole diffs intentional `--version` branding (verified 2026-12-23).
- [x] `SigmaOS-dpkg-shlibdeps` — DONE 2026-12-23: re-verified vs dpkg-shlibdeps 1.22.6 on synthetic ELF+shlibs fixtures; joined-option scenarios byte-identical; edges: --version branding, -v stream interleave, perl-hash order.
- [x] `SigmaOS-dpkg-genbuildinfo` — DONE 2026-12-23: re-verified vs dpkg-genbuildinfo 1.22.6 on synthetic build tree; all scenarios byte-identical incl. full .buildinfo; fixed eval-N diag + empty -c/-u edges.

**apt family audit (2026-12-21 sweep)** — 26 `SigmaOS-apt-*`/`SigmaOS-aptdaemon`
repos exist (365–3,652 src LOC each, all with unit tests). `apt-config`
(~90 scenarios) and `apt-extracttemplates` (~30 scenarios) are now
differential-verified byte-identical vs apt 2.8.4, and `apt-sortpkgs`
ships its own harness; `apt-cacher` and `apt-rdepends` have harness-like
test dirs. `apt` (1,310 LOC) and `apt-sortpkgs` (3,652 LOC) are the
largest ports. Next step: `apt-get`, `apt-cache`, `apt-mark`,
`aptitude`-class tools — build byte-identical differential harnesses
against the installed tools, reusing the dpkg/apt port patterns.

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
