# Wave-2 Distribution Gaps — Implementation Plan

Concrete next-work plan for the four verified gaps named in
`DISTRO_INSPIRATION_PLAN.md` (2026-12-21 audit). Each entry names the
owning repo, the existing code surface to extend, the data model, the
tests to add, and the Debian/Mint behavior being matched. Work items are
ordered cheapest-first; items 1–2 are independent and can land in
parallel.

Conventions for all four: GPL-3.0-or-later, `#![forbid(unsafe_code)]`,
AAA tests, `COMPONENT.toml` + `tools-sigmaos.sh` kept in sync, docs in
the repo wiki (staging here until per-repo wikis activate).

---

## 1. Phased updates (Debian `phased-update` / `apt` `Phased-Update-Percentage`)

**Reference behavior.** Debian marks selected packages
`Phased-Update-Percentage: N` in the Packages index; apt installs the
update only on a deterministic fraction (~N%) of machines, keyed by a
stable hash of the machine identity, so a bad update reaches a slice
first. `update-manager`/unattended-upgrades honor it; security-pocket
updates bypass phasing.

**SigmaOS fit.** Two-layer design matching the existing split:

- `SigmaOS-pockets` — add `phased: Option<PhasedUpdate>` to
  `PocketEntry` (`src/lib.rs` ~line 135): fields `percentage: u8`,
  `started: String` (ISO date), `updated: Option<String>`.
  `PocketDb::candidate()` stays pure; add
  `PocketDb::phased_candidates(installed, machine_key)` returning
  `(Package, bool /*phased-hold*/)` pairs. Deterministic rollout check:
  `fn in_phased_rollout(machine_key: &str, pkg: &str, pct: u8) -> bool`
  using a stable hash (e.g. FNV-1a or seahash of
  `machine_key + pkg-name`) mod 100 < pct — must be stable across
  processes, no RNG.
- `SigmaOS-update-system` — `updater.rs` candidate loop consults
  `phased_candidates` before `pockets.candidate()`: held-back packages
  are reported as "phased, rolls out to N%" in the update list rather
  than silently skipped (Mint/apt UX parity). Machine key source:
  `/etc/machine-id` first, `SIGMAOS_MACHINE_KEY` env override for
  tests.
- `SigmaOS-pkgs-deb` — `scripts/publish-deb.sh` + reprepro flow gains
  an optional `--phase N` that stamps `Phased-Update-Percentage` into
  the generated Packages index (reprepro `override`/`hook` or a
  post-publish index rewrite — verify against reprepro's supported
  knobs first; if reprepro cannot inject it, document the index-rewrite
  step explicitly).

**Tests.** Unit: hash stability, boundary percentages (0, 100),
security-pocket bypass. Integration: `solver_repo_json_with_held`
variant that marks phased holds distinctly from `apt-mark hold`.
E2E (later): two fake machine keys observe different candidate sets.

**Explicitly out of scope (YAGNI):** per-package phased history,
manager-side "force install anyway" UI — the hold report is enough.

---

## 2. Snapshot/historical repositories (snapshot.debian.org model)

**Reference behavior.** snapshot.debian.org serves every published
package version at a dated URL
(`archive/debian/YYYYMMDDTHHMMSSZ/pool/...`), letting users install or
downgrade to the state of the archive on a given date. `snapshot` also
offers a date→snapshot-lookup API.

**SigmaOS fit.** `SigmaOS-mirror` already fetches/stages/promotes
(`src/fetch.rs`, `apply.rs`, `state.rs`); `SigmaOS-pockets` keeps
per-pocket package lists. Gap: no dated snapshot unit.

- `SigmaOS-mirror` — new `src/snapshot.rs`: a `Snapshot` record
  `{timestamp: String, pockets: BTreeMap<String, Vec<Package>>}`,
  `snapshot save|list|gc` subcommands in `main.rs`. Snapshot trigger:
  post-promote hook after each successful stage→stable promotion
  (hook point in `apply.rs`), plus manual `mirror snapshot create`.
  Storage: `snapshots/YYYYMMDDTHHMMSSZ/` beside the pool, hardlinked
  where the FS allows (cp --reflink=auto semantics).
- `SigmaOS-pockets` — `PocketDb::load_snapshot(path)` rehydrating a
  `PocketDb` from a snapshot dir, so `apt`-equivalent tooling can
  resolve "what was installable on date X".
- `SigmaOS-pkgs-deb` — publish workflow records the snapshot timestamp
  into the release metadata it already emits.

**Tests.** Round-trip save/load byte-equality; snapshot of a promoted
pocket resolves identical candidates; `gc` keeps last N + any pinned.

**Explicitly out of scope:** HTTP date-lookup API, cross-snapshot
diffing UI — the on-disk format + CLI is the substrate; the API is a
later component (`sigmaos-snapshot-api` if ever needed).

---

## 3. Kernel-vs-regular update separation (Linux Mint Update Manager)

**Reference behavior.** Mint's Update Manager splits the update list
into "Linux kernels" and "regular updates" (plus driver updates), each
with its own select-all/notify policy; kernel updates can be deferred
or held as a group without holding unrelated packages.

**SigmaOS fit.** `SigmaOS-update-system` already has `channel.rs`
(pocket/channel selection) and `updater.rs` (candidate enumeration).
`SigmaOS-pkgs` ships `linux-sigmaos*` kernel packages — they are
already distinguishable by name pattern and by living in their own
PKGBUILD family.

- `SigmaOS-update-system` — classify candidates in `updater.rs`:
  `enum UpdateLane { Kernel, Driver, Regular, Security }` derived from
  package metadata (`kernel`/`linux-sigmaos*` name match first;
  `VulnerabilityType`-adjacent security-pocket membership for
  Security; driver heuristics = packages providing kernel modules —
  start name-based, refine later). `main.rs` gains `--lane kernel|
  regular|all` filter and per-lane summary counts in the default
  listing, matching Mint's grouped display.
- `SigmaOS-pockets` — optional `lane` tag on `PocketEntry` so a pocket
  can *declare* its lane (e.g. a `kernel` pocket) instead of relying
  on name heuristics; name-match remains the fallback.
- Config: `update-system.toml` `[lanes]` section —
  `kernel.auto_notify = false`, `kernel.defer = true` style policies
  (Mint parity: kernels don't auto-install).

**Tests.** Classification unit tests over synthetic package sets;
config parsing; `--lane` filter correctness.

**Explicitly out of scope:** GUI grouping widgets (shell work, not
this repo), driver-lane firmware semantics beyond name classification.

---

## 4. Debian Security Tracker / debsecan gap

**Reference behavior.** debsecat/dsa-tracker maps CVE IDs to
(source)packages with per-release status: `vulnerable`,
`fixed in <version>`, `no-dsa` (won't fix / no security impact),
`undetermined`. `debsecan --suite` reports which installed packages
are affected.

**SigmaOS fit.** `SigmaOS-security-audit` already models
`Vulnerability { id, VulnerabilityType::CVE|XSA|SSA, package,
severity, ... }` with JSON persistence — but nothing ties a CVE to a
*fixed version* or maps it onto shipped `SigmaOS-pkgs-deb` versions
per pocket.

- `SigmaOS-security-audit` — extend `Vulnerability` with
  `fixed_version: Option<String>` and `status: VulnStatus
  {Vulnerable, FixedIn, NoDsa, Undetermined}` (serde-defaulted for
  backward compat with existing state files). `list_by_package`
  already exists; add `affected_installed(installed: &[Package])`
  comparing `fixed_version` against installed versions via the
  pkg-core `Version` ordering.
- `SigmaOS-pkgs-deb` — new `scripts/cve-status.sh` (or a small Rust
  bin if the repo prefers): reads the reprepro `Packages` indices for
  `trixie-sigmaos`/`trixie-sigmaos-security`, joins against the
  security-audit CVE store, emits a per-pocket "vulnerable /
  fix-available / no-dsa" report — the debsecan `--suite` equivalent.
- Data ingestion (later): a tracker-sync job populating CVE records —
  out of scope for the first pass; the schema + report work without it.

**Tests.** Version-comparison correctness (epoch/revision handling —
reuse pkg-core `Version`), status classification, report rendering
against fixture Packages indices.

**Explicitly out of scope:** auto-filing CVEs, live CVE feed sync,
Ubuntu-ESM-style extended support tracking.

---

## Suggested order & ownership

| # | Feature | Primary repo | Depends on | Effort |
|---|---------|--------------|------------|--------|
| 3 | Kernel-vs-regular lanes | `SigmaOS-update-system` | none | S |
| 1 | Phased updates | `SigmaOS-pockets` + `SigmaOS-update-system` + `SigmaOS-pkgs-deb` | none | M |
| 2 | Snapshot repos | `SigmaOS-mirror` + `SigmaOS-pockets` | none | M |
| 4 | CVE→package status | `SigmaOS-security-audit` + `SigmaOS-pkgs-deb` | pkg-core `Version` | M |

Items 1–4 are mutually independent; sequence 3→1→2→4 by ascending
cross-repo surface. Each lands as its own PR series per repo rules
(tests first, `cargo fmt/clippy/test` clean, wiki/STATUS.md updated).
