# SigmaOS-dpkg-buildapi

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS component `dpkg-buildapi` — a faithful Rust port of the
reference `dpkg-buildapi` perl tool and its `Dpkg::Control::Info`,
`Dpkg::Control::HashCore`, `Dpkg::Deps` and `Dpkg::BuildAPI` pieces
(dpkg 1.22.x). Reports the dpkg build API level declared by a source
package's `Build-Depends*` fields, or the `DPKG_BUILD_API`
environment override.

## Usage

```bash
cargo build && cargo test
dpkg-buildapi [-c<control-file>]   # default debian/control
```

Output is the level (`0` or `1`) on stdout; diagnostics on stderr.

## CLI surface

- `-c<control-file>` — attached form only (`-cfoo`); the regex is
  unanchored so `--check` reads file `heck` and `x-cy` reads `y`.
- `-?`/`--help` (prefix/suffix quirks), `--version`, `--` terminator,
  "no arguments accepted" for operands — all matching the perl loop.

## Implementation notes

- deb822 parser replicates `HashCore::parse`: tied-hash
  case-insensitive field names, `#` comments only at column 0,
  `.`-prefixed continuation quirk, cumulative `$.` line numbers in
  `syntax error in <desc> at line N` diagnostics, first-stanza
  `Source` requirement, later-stanza `Package`+`Architecture`
  requirements, single-token no-colon lines as undef-valued fields.
- Dependency engine is a hand port of `Dpkg::Deps::Simple` +
  `deps_parse(build_dep=>1, reduce_restrictions=>1)`: `:native`/`:any`
  archquals, `(<<|<=|=|>=|>>|<|>)` relations with `<`/`>` deprecation
  warnings, `[arch …]`/`[!arch]` restriction lists (illegal names are
  fatal `error()`s), `<profile>` DNF formulas evaluated against
  `DEB_BUILD_PROFILES`, `can't parse dependency` warnings that discard
  the whole list → level `0`.
- `get_build_api`: env var wins outright (skips dep parsing); dep
  versions must be `=` relations; conflicts use dpkg version equality
  (`01` == `1`, last wins); final level must match `/^[0-9]+$/` and be
  `<= 1`.
- Control loading replicates `Dpkg::Interface::Storable`: `-` reads
  stdin, `.gz`/`.bz2`/`.lzma`/`.xz` spawn external decompressors whose
  exit status is checked at close (`subprocerr`), directories produce
  `cannot close`, missing files `cannot read`.
- Diagnostics replicate perl `die` `$!` semantics — exit 25 on
  non-tty via the `DPKG_COLORS` ENOTTY probe — and
  `DPKG_COLORS=always` emits Term::ANSIColor bold/bold-red/bold-yellow
  report formatting.

## Verification

- `cargo test` — 8 tests (AAA cli suite + version-equality unit tests).
- Differential harness: **265/265 scenarios byte-identical** vs
  `dpkg-buildapi` 1.22.6ubuntu6.6 across three rounds — arg parsing,
  control-file structure/parse errors, dep grammar (arch/profile/
  relation/version edges), env vars, compression loading, corrupt
  archives, and color/errno exit codes.
- Gates: `cargo clippy --all-targets -- -D warnings`,
  `cargo fmt --check`.

## Build & Test

```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [SigmaOS Home](../Home)
- [SigmaOS-dpkg-architecture](../SigmaOS-dpkg-architecture)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildapi](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildapi)
