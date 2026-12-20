# SigmaOS-dpkg-parsechangelog

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-parsechangelog — dpkg-parsechangelog-compatible Debian changelog parser (entries, trailer epoch, JSON/deb822) + .deb overlay packaging
`dpkg-parsechangelog` (dpkg-dev). Parses Debian changelog files
(`debian/changelog` style and RFC 822 style, auto-detected) and emits
deb822/JSON-style field output.

## CLI surface (upstream-compatible)
- Input: positional file or `-` for stdin; `debian/changelog` default.
- Selection: `-c/--count`, `-o/--offset`, `-n`, `-s/--since`, `-u/--until`,
  `-f/--from`, `-t/--to` version ranges; `--all`, `--reverse`.
- Output: `-l` list mode, `-S/--show-field`, `--format` (debian/rfc822),
  `--file` output target.
- Formats: `-F` force format (debian/rfc822); gzip/bzip2/xz input.

## Parity status
Differential-tested against Ubuntu `dpkg-parsechangelog` 1.22.6ubuntu6.6:
- **38/38 PASS** on the option-matrix sweep (stdout, stderr, and exit code
  compared byte-for-byte).
- Real-changelog sweeps on gzipped dpkg/bash changelogs across
  `--all`/`--reverse`/`-c`/`-s`/`-u`/`-f`/`-t`/`-o`/`-S`/`--format rfc822`
  and malformed-input error paths — all identical.
- Perl-fidelity details ported: lazy numeric coercion warnings
  (`Argument "..." isn't numeric in numeric OP (SYM) at
  .../Dpkg/Changelog.pm line N[, <HANDLE> line M].`), `abort_early`
  range-parse aborts, `$!`/errno-derived exit statuses, and
  filehandle-context (`<$filehandle>` / `<$output_pipe>` / `<STDIN>`)
  diagnostics via an `IoCtx` model.

## Build & Test
```sh
cargo build
cargo test          # 7 unit + 1 AAA integration test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## Known gaps
- `--distribution` filter not yet implemented.
- Perl hash-iteration order in multi-entry debug diagnostics is replaced
  by deterministic sorted order (cosmetic only).

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-parsechangelog](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-parsechangelog)

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-parsechangelog)
- [Full component guide](../SigmaOS-dpkg-parsechangelog)
- [SigmaOS Home](../Home)
