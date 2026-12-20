# SigmaOS-dpkg-scanpackages

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-scanpackages — dpkg-scanpackages-compatible Packages index generator: .deb control extraction (ar+tar+gz/xz/zst), MD5/SHA1/SHA256 checksums, sorted deb822 output (verified byte-identical vs dpkg 1.22) + .deb overlay packaging
`dpkg-scanpackages` perl tool (dpkg 1.22.x): scans a directory tree for
`.deb` binary packages and emits a Debian Packages index on stdout.

## What it does
- Recursively finds `*.deb` files (File::Find-compatible traversal:
  readdir order, depth-first LIFO directory stack, symlink following
  with inode dedup, top-level symlink resolution).
- Extracts control data via `dpkg-deb -I <deb> control` and parses it as
  a `Dpkg::Control` CTRL_REPO_PKG stanza.
- Computes `MD5sum`/`SHA1`/`SHA256` checksums (`-h` selects a subset) and
  `Size`; `-M` adds `X-Medium`.
- Applies maintainer override files (`pkg priority section maintainer`,
  `old => new` and `//`-separated maintainer lists) plus `-e` extra
  per-field overrides; emits the upstream warning blocks for
  multi-instance, changed/same maintainer, missing and spurious
  overrides.
- `--multiversion` keeps all versions; otherwise the newest
  (`Dpkg::Version` `REL_GT`) wins with a warning.

## Parity notes
- Replicates Getopt::Long `posix_default bundling_values
  no_ignorecase` quirks (bundled shorts, `--x` single-char long forms,
  `--opt=` rules) and perl `use warnings` diagnostics verbatim.
- Diagnostics match upstream `$!`/`$?` semantics: lazy `-t` tty probe
  leaves ENOTTY(25), EOF reads clear errno, `die` exits `$!` else
  `$?>>8` else 255, and `DPKG_COLORS` controls report coloring.
- Compressed override files are read through external
  gzip/bzip2/xz/lzma like `Dpkg::Compression::FileHandle`.
- Differential-verified: **~200 scenarios byte-identical** vs real
  `dpkg-scanpackages` 1.22.6ubuntu6.6 (stdout/stderr/exit code).

## Usage
```bash
dpkg-scanpackages [<option>...] <binary-path> [<override-file> [<path-prefix>]] > Packages
```

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-scanpackages)
