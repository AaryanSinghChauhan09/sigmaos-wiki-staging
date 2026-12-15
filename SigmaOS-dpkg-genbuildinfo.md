# SigmaOS-dpkg-genbuildinfo

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS component `dpkg-genbuildinfo` — a faithful Rust port of the
reference `.buildinfo` generator (dpkg 1.22.x perl `dpkg-genbuildinfo`
plus its `Dpkg::Dist::Files`, `Dpkg::Checksums`, `Dpkg::Deps`,
`Dpkg::Control::FieldsCore` and `Dpkg::Vendor` pieces). Generates
`.buildinfo` files for source and binary builds, including the
`Installed-Build-Depends` dependency closure over the dpkg status
database and the vendor `Environment`/`Build-Tainted-By` fields.

## Usage

```bash
cargo build && cargo test
```

## CLI surface

- `--build=<type>[,…]` — `full`, `source`, `binary`, `any`, `all`
  (default `full`); repeatable/combinable like the reference.
- `-c<control-file>`, `-l<changelog-file>`, `-f<files-list-file>`,
  `-u<upload-files-dir>` — attached-option forms only, matching the
  perl `Getopt::Long` pass-through parser.
- `-F<format>` — changelog format restricted to `[0-9a-z]+`.
- `-O` (stdout) / `-O<file>` (explicit output path; `debian/files`
  records `basename(<file>)`).
- `--always-include-kernel`, `--always-include-path`,
  `--admindir=<dir>`, `-?`/`--help`, `--version`.

## Implementation notes

- Changelog data comes from `sigmaos-dpkg-parsechangelog`
  (`parse_changelog_range_io`/`select_entries_io` with the lazy
  numification `IoCtx` model): latest entry plus the offset-1 entry
  for `Binary-Only` source versions, including perl's
  `Use of uninitialized value` warnings when no previous entry
  exists.
- `debian/files` (`Dpkg::Dist::Files`) is loaded lazily inside
  generation at the upstream position — after the `.dsc` checksum,
  before binary-artifact checksums, unconditionally. Supports `-`
  (stdin), `.gz`/`.bz2`/`.lzma`/`.xz` decompression via external
  filters, duplicate-entry warnings, and the two distinct
  `badly formed line` / `badly formed file name` diagnostics.
- Attr pairs replicate perl's `split /=/` flattening, including
  undef values that emit the `Files.pm line 198` uninitialized
  warning on save.
- Non-stdout runs lock `debian/control` (or the `-c` file) with
  `flock`, rewrite `debian/files` via `<files>.new` + rename, then
  write `<out>.new` + rename — same ordering as upstream.
- `Installed-Build-Depends` is the full `parse_status` port:
  essential-package + vendor `builtin-build-depends` seeds,
  Build-Depends/Build-Depends-Arch/Build-Depends-Indep closure with
  archqual propagation and virtual-package providers.
- Vendor layer implements `builtin-build-depends`,
  `builtin-system-build-paths` (`/build/`), and `build-tainted-by`
  (merged-usr symlink + `/usr/local` scans); Debian vendor inherited
  by Ubuntu per `Dpkg::Vendor::Debian`.
- Diagnostics replicate perl `die`/`syserr`/`error` exit statuses via
  a `$!` errno model (`ENOTTY` leak from the color probe included).

## Verification

- `cargo test` — 11 tests including end-to-end differential runs
  against the reference binary (build types, `-O` variants, error
  paths).
- Differential harness: **73/74 scenarios byte-identical** vs
  `dpkg-genbuildinfo` 1.22.6ubuntu6.6 (stdout/stderr/rc plus the
  resulting `debian/files` and output trees); the only diff is the
  intentional SigmaOS `--version` branding.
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
- [SigmaOS-dpkg-parsechangelog](../SigmaOS-dpkg-parsechangelog)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-genbuildinfo](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-genbuildinfo)
