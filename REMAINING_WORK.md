# SigmaOS — Remaining Work & Next Steps

> Single authoritative backlog for contributors and AI agents. Ordered by
> release impact (Debian/Mint-style release criteria first, then parity
> sweeps, then breadth). Each item names the owning repo and the
> verification command — pick the top unchecked item and work it.
>
> Last refreshed: 2026-12-25. Regenerate rather than append; mark items
> done by deleting them and noting the evidence in `Development-Log`.
> Verified core Rust suites (2026-12-25): **220/220 checked-out Rust `SigmaOS-*` crates pass `cargo test --offline`** (including `SigmaOS-ISO`, `SigmaOS-kernel`, `SigmaOS-lintian`, and all 27 `SigmaOS-systemd-*` unit/daemon sub-components; **`audit_debian_derivative_parity.py`: 206/206 passed, 0 failed**; **`make verify`: 31/31 pass, 0 warn, 0 fail**; **`SigmaOS-pkgs-deb/tests/smoke-debs.sh`: `10 .deb(s)` built, extracted & smoke-checked**), including `SigmaOS-apt-cache` (`86/86`), `SigmaOS-debconf` (`73/73`), `SigmaOS-dpkg` (`66/66`), `SigmaOS-unattended-upgrades` (`35/35`), `SigmaOS-reprepro` (`34/34`), `SigmaOS-cloud-init` (`33/33`), `SigmaOS-systemd` (`31/31`), `SigmaOS-deb-to-pkg` (`31/31`), `SigmaOS-initramfs` (`30/30`), `SigmaOS-apt` (`29/29`), `SigmaOS-bubblewrap` (`28/28`), `SigmaOS-dpkg-repack` (`26/26`), `SigmaOS-debian-app-runner` (`26/26`), `SigmaOS-debian-compat` (`25/25`), `SigmaOS-startup-manager` (`24/24`), `SigmaOS-mintsources` (`22/22`), `SigmaOS-system76-power` (`22/22`), `SigmaOS-dbus` (`22/22`), `SigmaOS-kernelstub` (`21/21`), `SigmaOS-mmdebstrap` (`20/20`), `SigmaOS-live-usb-builder` (`20/20`), `SigmaOS-packages` (`20/20`), `SigmaOS-mintnanny` (`18/18`), `SigmaOS-aptitude` (`18/18`), `SigmaOS-apt-cacher-ng` (`17/17`), `SigmaOS-dpkg-mergechangelogs` (`17/17`), `SigmaOS-mintbackup` (`17/17`), `SigmaOS-network-setup` (`19/19`), `SigmaOS-chrony` (`19/19`), `SigmaOS-daemon-apt` (`19/19`), `SigmaOS-pacman-alternatives` (`17/17`), `SigmaOS-waybar-themes` (`17/17`), `SigmaOS-firejail` (`16/16`), `SigmaOS-macchanger` (`16/16`), `SigmaOS-netplan` (`16/16`), `SigmaOS-subiquity` (`16/16`), `SigmaOS-debtags` (`16/16`), `SigmaOS-dpkg-deb` (`15/15`), `SigmaOS-tor` (`15/15`), `SigmaOS-udevd` (`14/14`), `SigmaOS-mintupdate` (`15/15`), `SigmaOS-apt-transport-https` (`15/15`), `SigmaOS-image-viewer` (`13/13`), `SigmaOS-logrotate` (`13/13`), `SigmaOS-apt-key` (`13/13`), `SigmaOS-dhcp-client` (`13/13`), `SigmaOS-changelog` (`13/13`), `SigmaOS-linux-mint` (`13/13`), `SigmaOS-dpkg-buildflags` (`12/12`), `SigmaOS-dpkg-parsechangelog` (`12/12`), `SigmaOS-fwupd` (`12/12`), `SigmaOS-mintstick` (`12/12`), `SigmaOS-quilt` (`12/12`), `SigmaOS-apt-transport-tor` (`12/12`), `SigmaOS-apt-file` (`11/11`), `SigmaOS-debhelper` (`11/11`), `SigmaOS-dpkg-maintscript-helper` (`11/11`), `SigmaOS-mintlocale` (`11/11`), `SigmaOS-tasksel` (`11/11`), `SigmaOS-apt-listchanges` (`11/11`), `SigmaOS-apt-utils` (`9/9`), `SigmaOS-cinnamon-menus` (`9/9`), `SigmaOS-debootstrap` (`9/9`), `SigmaOS-debsums` (`9/9`), `SigmaOS-dpkg-buildpackage` (`9/9`), `SigmaOS-mint-drivers` (`9/9`), `SigmaOS-pve-manager` (`9/9`), `SigmaOS-update-alternatives` (`9/9`), `SigmaOS-apt-ftparchive` (`8/8`), `SigmaOS-apt-show-source` (`8/8`), `SigmaOS-flatpak-manager2` (`8/8`), `SigmaOS-live-iso` (`8/8`), `SigmaOS-aptdaemon` (`8/8`), `SigmaOS-debc` (`8/8`), `SigmaOS-desktop` (`10/10`), `SigmaOS-apt-extracttemplates` (`10/10`), `SigmaOS-display-manager` (`10/10`), `SigmaOS-genoffice` (`10/10`), `SigmaOS-ilovepdf` (`10/10`), `SigmaOS-live-media` (`10/10`), `SigmaOS-mangohud` (`10/10`), `SigmaOS-polkit` (`10/10`), `SigmaOS-aptkit` (`8/8`), `SigmaOS-file-manager-system` (`9/9`), `SigmaOS-apt-cdrom` (`9/9`), `SigmaOS-apt-listbugs` (`9/9`), `SigmaOS-bluetoothd` (`9/9`), `SigmaOS-dhcp-relay` (`9/9`), `SigmaOS-init` (`9/9`), `SigmaOS-linux-debian` (`9/9`), `SigmaOS-live-installer` (`9/9`), `SigmaOS-udev-rules` (`9/9`), `SigmaOS-binutils` (`7/7`), `SigmaOS-betteroffice` (`7/7`), `SigmaOS-craft` (`7/7`), `SigmaOS-kernel` (`7/7`), `SigmaOS-audio-manager` (`7/7`), `SigmaOS-cups-filters` (`7/7`), `SigmaOS-grub` (`7/7`), `SigmaOS-man-db` (`7/7`), `SigmaOS-debdiff` (`7/7`), `SigmaOS-dpkg-scan` (`7/7`), `SigmaOS-kernel-debian` (`7/7`), `SigmaOS-preseed` (`7/7`), `SigmaOS-apt-mark` (`6/6`), `SigmaOS-cinnamon-desktop` (`6/6`), `SigmaOS-devscripts` (`6/6`), `SigmaOS-apt-mint` (`6/6`), `SigmaOS-declarative-operating-system-configuration` (`6/6`), `SigmaOS-firewall` (`6/6`), `SigmaOS-initramfs-tools` (`6/6`), `SigmaOS-list-unreleased` (`6/6`), `SigmaOS-system-tools` (`6/6`), `SigmaOS-mint` (`7/7`), `SigmaOS-mint-drawing` (`6/6`), `SigmaOS-mint-editor` (`8/8`), `SigmaOS-dpkg-dev` (`6/6`), `SigmaOS-dpkg-divert` (`6/6`), `SigmaOS-webapp-manager` (`6/6`), `SigmaOS-apparmor` (`5/5`), `SigmaOS-automated-installation` (`5/5`), `SigmaOS-blueman` (`5/5`), `SigmaOS-bluetooth-manager` (`5/5`), `SigmaOS-bootloader-installation` (`5/5`), `SigmaOS-bootloader-theme` (`5/5`), `SigmaOS-cinnamon` (`5/5`), `SigmaOS-cinnamon-control-center` (`5/5`), `SigmaOS-cinnamon-screensaver` (`5/5`), `SigmaOS-cinnamon-settings-daemon` (`5/5`), `SigmaOS-cinnamon-themes` (`5/5`), `SigmaOS-default-application-manager` (`5/5`), `SigmaOS-dnssec-validation` (`5/5`), `SigmaOS-live-environment` (`5/5`), `SigmaOS-nixos-configuration` (`5/5`), `SigmaOS-dracut` (`5/5`), `SigmaOS-udev` (`5/5`), `SigmaOS-dpkg-source` (`5/5`), `SigmaOS-lightdm-settings` (`5/5`), `SigmaOS-ufw` (`5/5`), `SigmaOS-autopkgtest` (`4/4`), `SigmaOS-alsa-subsystem` (`4/4`), `SigmaOS-dns-over-tls` (`4/4`), `SigmaOS-flatpak-builder` (`4/4`), `SigmaOS-flatpak-portals` (`4/4`), `SigmaOS-flatpak-sandbox-management` (`4/4`), `SigmaOS-libudev0-shim` (`4/4`), `SigmaOS-mint-encryption-tool` (`4/4`), `SigmaOS-mintinstall` (`5/5`), `SigmaOS-lxc` (`4/4`), `SigmaOS-sbuild` (`4/4`), `SigmaOS-firmware-manager` (`3/3`), `SigmaOS-live-build` (`3/3`), `SigmaOS-debian-installer` (`3/3`), `SigmaOS-nvidia-settings` (`3/3`), `SigmaOS-piuparts` (`3/3`), `SigmaOS-session-manager2` (`3/3`), `SigmaOS-calamares` (`2/2`), `SigmaOS-cron` (`2/2`), `SigmaOS-init-systemd` (`2/2`), `SigmaOS-lintian` (`2/2`), `SigmaOS-mx-tools` (`2/2`), `SigmaOS-needrestart` (`2/2`), `SigmaOS-popsicle` (`2/2`), `SigmaOS-repoman` (`2/2`), `SigmaOS-hidpi-daemon` (`2/2`), `SigmaOS-lightdm` (`1/1`), `SigmaOS-btrfs` (`1/1`), `SigmaOS-checkmate` (`1/1`), `SigmaOS-debtap` (`1/1`), `SigmaOS-grub-configurator` (`1/1`), `SigmaOS-init-openrc` (`1/1`), `SigmaOS-init-runit` (`1/1`), `SigmaOS-timeshift` (`1/1`).
> See also: [SigmaOS-1.0-Product-Integration-Roadmap](SigmaOS-1.0-Product-Integration-Roadmap), [OS-Layer-Architecture-Mapping](OS-Layer-Architecture-Mapping), [Debian-And-Derivatives-Gap-Analysis](Debian-And-Derivatives-Gap-Analysis), [Pop-OS-Parity-And-Gaps](Pop-OS-Parity-And-Gaps), [Bodhi-Linux-Parity-And-Gaps](Bodhi-Linux-Parity-And-Gaps), [Multi-Distro-Parity-And-Gaps](Multi-Distro-Parity-And-Gaps), and [What-Prevents-SigmaOS-From-Running](What-Prevents-SigmaOS-From-Running).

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
| apt-mark | apt-mark 2.8.4 | all show*/mark/minimize + failure paths byte-identical |
| dpkg-parsechangelog | dpkg-parsechangelog 1.22.6 | 14,088 comparisons byte-identical |
| dpkg-query | dpkg-query 1.22.6 | 496/504 (only --version branding) |
| dpkg-source | dpkg-source 1.22.6 | 26/27 CLI + byte-identical -b/-x artifacts |

**Remaining queue** (pick in this order — smallest/most self-contained
first; reuse sibling port patterns):

- [x] `SigmaOS-dpkg-genbuilddeps` — DONE 2026-12-24: re-verified
      byte-identical vs devscripts 2.26.18 `dpkg-genbuilddeps.sh` across
      ~15 stubbed scenarios (depcheck arg pass-through, exit-3
      propagation, command-not-found 127 + bash line diagnostics,
      argv[0] messages); fixed `--help`/`--version` exit codes (were 1,
      upstream `exit 0`).
- [x] `SigmaOS-dpkg-md5sums` — DONE 2026-12-24: gates green (fmt/clippy/
      7 tests). SigmaOS-native — upstream `dpkg-md5sums` was removed
      from dpkg before 1.21; no live reference exists to diff against.
- [x] `SigmaOS-dpkg-shlibs` — DONE 2026-12-24: gates green after
      MSRV fix (LazyLock→OnceLock, `4c1f4c8`). SigmaOS-native port of
      the `Dpkg::Shlibs` perl module internals (still shipped inside
      dpkg 1.23.x for dpkg-shlibdeps/dpkg-gensymbols); custom CLI, no
      upstream binary to diff.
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
test dirs, and `apt-mark` is now differential-verified byte-identical
vs apt-mark 2.8.4 (full pkgcache.bin v16 decoder + depcache
minimize-manual + StateChanges::Save dpkg paths). `apt` (1,310 LOC)
and `apt-sortpkgs` (3,652 LOC) are the
largest ports. Next step: `apt-get`, `apt-cache`,
`aptitude`-class tools — build byte-identical differential harnesses
against the installed tools, reusing the dpkg/apt port patterns.

## P1.5 — GNU coreutils CLI fidelity port (active, 2026-12-25 audit)

Fleet-wide program porting each `SigmaOS-<tool>` repo to a faithful
reimplementation of the corresponding GNU coreutils 9.x utility —
byte-identical stdout/stderr/exit-code, including getopt permutation,
quoting, errno text, and help/version output.

**Method (proven, reuse for every remaining item):**

1. Build the reference from the GNU coreutils 9.4 tarball
   (`./configure && make src/<tool>`) — distro `kill`-class tools may be
   shadowed by procps/busybox, so always build from source.
2. Create argv[0]-normalized PATH shims (`exec -a <tool>`) for both
   binaries so diagnostics compare cleanly.
3. Differential matrix: option matrix + randomized argv-permutation fuzz
   (thousands of cases) + `POSIXLY_CORRECT` variants + real-error paths
   (ESRCH/EPERM/EINVAL). Mask only inherently nondeterministic output
   (timing, uninitialized-memory reads in the reference).
4. Gates per repo: `cargo build`, `cargo test`,
   `cargo clippy --all-targets --all-features -- -D warnings`,
   `cargo fmt --check`; binary-level AAA tests in `tests/`.
5. Known-tricky semantics already solved and documented in the ported
   repos: glibc `getopt_long` PERMUTE/`exchange()` state machine
   (`SigmaOS-kill/src/lib.rs`), gnulib `fts` trailing-slash + inode-sort
   (`SigmaOS-rm`, `SigmaOS-chown`), `xstrtol`/`argmatch`/`human_readable`
   (`SigmaOS-dd`, `SigmaOS-split`, `SigmaOS-cksum`), digest.c check-mode
   (`SigmaOS-md5sum`, `SigmaOS-sum`, `SigmaOS-cksum`).

**Verified byte-identical vs GNU coreutils (this program):**
`cat`, `chgrp`, `chmod`, `chown`, `chroot`, `cksum`, `cut`, `dd`,
`dircolors`, `echo`, `expand`, `false`, `fold`, `join`, `kill`,
`md5sum`, `nl`, `od`, `paste`, `realpath`, `rm`, `split`, `sum`,
`timeout`, `true`, `unexpand`, `comm`, `env`, `stty`, `stat` — plus the small/no-op family (`yes`, `basename`, `dirname`,
`printenv`, `tty`, `logname`, `hostid`, `nproc`, `uname`,
`whoami`, `users`, `groups`, `id`, `sleep`, `sync`, `unlink`,
`mkdir`, `rmdir`, `mkfifo`, `mknod`, `mktemp`, `ln`, `readlink`,
`pwd`, `test`, `expr`, `factor`, `seq`, `shuf`, `tsort`, `ptx`,
`printf`, `wc`, `head`, `tr`, `uniq`, `fmt`, `numfmt`)
ported in earlier sweeps — spot-check
STATUS.md "Test evidence" per repo before claiming.

**Remaining naive-stub queue** (audited 2026-12-25 via `src/main.rs`
scan — all share the same tell-tale: hardcoded `Usage:` help,
`(SigmaOS) 0.1.0` version, ad-hoc `match` arg parsing, no getopt):

| Repo | GNU spec size | Notes |
|---|---|---|
| `SigmaOS-cp` | copy.c ~2.6k lines | pairs with `mv` — port `copy.c`/`copy-internal.c` once, share |
| `SigmaOS-mv` | mv.c ~1.1k + copy.c | same shared engine as cp |
| `SigmaOS-sort` | sort.c ~5k lines | largest remaining; needs `keycompare`, `fillbuf`, temp files |
| `SigmaOS-tail` | tail.c ~2.7k lines | `-f` follow + `--pid` + inotify-free polling semantics |
| `SigmaOS-pr` | pr.c ~2k lines | page formatting, columns, headers |
| ~~`SigmaOS-du`~~ | du.c ~1.6k + fts | **DONE** `fbdb4cc` — full fts.c-class walker, exclude.c, mountlist, human.c, argv-iter, nstrftime subset; 324-case matrix byte-identical vs GNU 9.4 |
| `SigmaOS-date` | date.c ~3k lines | `parse_datetime` is gnulib `parse-datetime.y` — biggest single lift |
| `SigmaOS-touch` | touch.c ~700 lines | naive stub; `-d`/`--date` needs gnulib parse-datetime subset |
| ~~`SigmaOS-df`~~ | df.c ~1.4k + mountlist.c | **DONE** `e2a9cde` — glibc getopt_long port, humblock/xstrtoumax base-0 + SI suffixes, --output FIELD_LIST, select/exclude, EACCES placeholders, GNU help/version; 400-case fuzz byte-identical vs GNU 9.4 |

**Done since audit:** `SigmaOS-timeout` (pushed `3f8538f`),
`SigmaOS-dircolors` (pushed `b73f8f5`), `SigmaOS-env` + `SigmaOS-stty`
(faithful ports already; fixed GNU-branded `--help`/`--version` text —
byte-identical), and `SigmaOS-stat` (full rewrite pushed `7497bab` —
statx mask-from-format, print_it directive engine with per-directive
make_format flag tables, H/L modifiers, escapes, quotearg port with
QUOTING_STYLE gated on literal `%N`, %N two-phase in-place make_format
rewrite, %m mountinfo walk, glibc getopt PERMUTE/REQUIRE_ORDER port;
~4200 differential cases incl. format + option-permutation fuzz, zero
non-volatile diffs), and `SigmaOS-du` (full rewrite pushed `fbdb4cc` —
fts walker with PHYSICAL/LOGICAL/COMFOLLOW deref, FTS_AGAIN upgrade,
tight/loose cycles, XDEV, >10000-entry inode sort incl. the
FTS_LOGICAL CWDFD quirk, exclude.c, mountlist, human.c, argv-iter,
nstrftime subset for --time, glibc getopt emulation, xstrtol base-0
for -d/-t; 324-case option matrix + env/files0-from/xdev/cycle suites
byte-identical vs GNU du 9.4), and `SigmaOS-df` (fidelity pass pushed
`e2a9cde` — real df.c main(): glibc getopt_long permutation +
abbreviations + optional --output arg, humblock with DF_BLOCK_SIZE/
BLOCK_SIZE/BLOCKSIZE env chain and POSIXLY_CORRECT 512, xstrtoumax
base-0 with K/M/G/T/P/E/Z/Y/R/Q + iB/B/D second suffixes,
mutual-exclusion + select/exclude-conflict diagnostics, GNU
help/version incl. UTF-8/ASCII author variants, locale quote(),
argv[0]-verbatim diagnostics; fixed human_readable non-autoscale
exponent-from-to_block_size (-BM suffix) and statvfs errno mapping
for EACCES/ENOENT "-" placeholders; 400-case argv fuzz + env/option
matrix byte-identical vs GNU df 9.4 modulo live-fs counter drift).

Pick order suggestion (smallest blast radius first): `touch` (needs gnulib parse-datetime port — shared with `date`),
`pr`, `tail`, `cp`+`mv` (shared copy.c), `sort`, `date` last.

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
