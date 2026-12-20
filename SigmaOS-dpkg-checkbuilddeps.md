# SigmaOS-dpkg-checkbuilddeps

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-checkbuilddeps — dpkg-checkbuilddeps-compatible Build-Depends satisfiability checker + .deb overlay packaging

Faithful Rust port of the reference `dpkg-checkbuilddeps` perl script and the
`Dpkg::Deps` module family (`Simple`/`AND`/`OR`/`Union`/`KnownFacts`),
`Dpkg::BuildProfiles`, `Dpkg::Control::Info`, and
`Dpkg::Interface::Storable` (dpkg 1.22.x).

## Parity surface

- Full CLI: `-A`/`-B`/`-I` field suppression, `-d`/`-c` dep overrides,
  `-a` host arch, `-P` build profiles, `--admindir`, `--help`, `--version`.
- Getopt::Long `posix_default bundling_values no_ignorecase` quirks:
  `-AB` bundling rejected, `--x` single-char long forms, no abbreviation,
  `--opt=` empty value is a missing argument, `--` terminator.
- Dependency engine: arch/profile restrictions, `:native`/`:any`
  archquals, version relations with `>`/`<` deprecation warnings,
  union-mode Build-Conflicts, `simplify_deps` implication.
- KnownFacts evaluation against `$admindir/status` installed packages
  and `Provides:` entries (arch-reduced, virtual-mode).
- Vendor hooks: `builtin-build-depends`/`builtin-build-conflicts`,
  Ubuntu `update-buildprofiles` noudeb rule, `DEB_BUILD_PROFILES` env.
- Diagnostics replicate perl `die` `$!` exit statuses (ENOTTY 25 vs 255)
  and deb822 parse errors with line numbers.

## Verification

- **Differential: 185/185 scenarios byte-identical** vs real
  `dpkg-checkbuilddeps` 1.22.6ubuntu6.6 (stdout/stderr/rc) across five
  harness rounds covering option parsing, dep evaluation, profiles,
  vendor builtins, and status/control edge cases.
- `cargo test` (5 integration tests), `cargo clippy --all-targets -D
  warnings`, `cargo fmt --check` all green.

## Usage
```bash
cargo build && cargo test
```

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-checkbuilddeps)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-checkbuilddeps](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-checkbuilddeps)
