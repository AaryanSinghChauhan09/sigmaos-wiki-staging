# SigmaOS-dpkg-scansources

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-scansources — dpkg-scansources-compatible Sources index generator: .dsc parsing, Source->Package rename, Directory/checksum synthesis (verified byte-identical vs dpkg 1.22) + .deb overlay packaging
`dpkg-scansources` perl tool (dpkg 1.22.x): scans a directory tree for
`.dsc` files and emits a Debian Sources index on stdout.

## What it does
- Recursively finds `*.dsc` files (File::Find-compatible traversal:
  readdir order, depth-first LIFO directory stack, symlink following
  with inode dedup).
- Parses deb822 control stanzas (including PGP armor blocks), renames
  `Source:` to `Package:`, and synthesizes `Directory:`,
  `Checksums-Md5/Sha1/Sha256:` and `Files:` fields.
- Applies override files: positional override, `-s` source overrides
  (`.src` derived from the regular override name), and `-e` extra
  per-field overrides.
- Sorts output by `Package.Version` unless `-n`/`--no-sort`.

## Parity notes
- Replicates Getopt::Long `posix_default bundling_values
  no_ignorecase` quirks and perl `use warnings` diagnostics verbatim
  (including undef-field warnings at upstream line numbers).
- Directory arguments, compressed override files, malformed entries,
  and per-file `eval{}` error capture all match the reference binary.
- Differential-verified: **118/118 scenarios byte-identical** vs real
  `dpkg-scansources` 1.22.6ubuntu6.6 (stdout/stderr/exit code).

## Usage
```bash
dpkg-scansources source-dir > Sources
dpkg-scansources -n pool/main/ override.txt "dists/sid/main/source/" > Sources
```

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scansources](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scansources)

## See Also

- [Registry entry](Component-SigmaOS-dpkg-scansources.md)
- [Sub-wiki home](SigmaOS-dpkg-scansources/Home)
- [SigmaOS Home](Home)
