# SigmaOS-dpkg-repack

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS component `dpkg-repack` — a faithful Rust port of the reference
`dpkg-repack` perl tool (dpkg 1.52). Rebuilds `.deb` packages from
installed package data by shelling out to `dpkg-query`/`dpkg-deb`
exactly like upstream.

## Usage

```bash
dpkg-repack [options] <package> [...]
dpkg-repack --generate <package>   # build tree only, no .deb
```

## CLI surface

- `-r`/`--root=<dir>` — alternate dpkg root (passed as
  `dpkg-query --root=<dir>/`).
- `-a`/`--arch=<arch>` — override `Architecture` in the control file.
- `-d`/`--deb-option=<opt>` — extra option forwarded to
  `dpkg-deb --build` (repeatable, space-joined).
- `-g`/`--generate` — leave the `dpkg-repack.<pkg>.XXXXXX` build tree
  and print `info:` build instructions instead of archiving.
- `--tag=<list>` — comma-separated `none`/`all`/`description`/`version`
  tags. **No `-t` short alias** (upstream quirk — `-t` is "Unknown
  option").
- `--help`/`-?`, `--version` — Getopt::Long `posix_default
  bundling_values no_ignore_case` semantics.

## Implementation notes

- Status stanza via `dpkg-query --root=<root>/ -s <pkg>` parsed with
  `Dpkg::Control`/`HashCore` rules; file list via `dpkg-query -L`
  under `LC_ALL=C`; control files via `dpkg-query --control-path`;
  payload via `cp -p`/`cp -pd`/`cp -a` (FIFOs); archive via
  `dpkg-deb --build` under `umask 022`.
- Non-root re-execs `fakeroot -u $0 @ARGV`; fakeroot is detected via
  `FAKED_MODE`/`LD_PRELOAD` env (rustix bypasses libc, so libfakeroot's
  `geteuid` interposition is invisible).
- Replicates upstream quirks verified against the real binary: the
  `foreach` no-op `$x++` means diversion annotation lines (e.g.
  `diverted by …`) are processed as filenames and warn "cannot find
  file"; the conffile `cannot find file` warning fires only for
  non-conffiles; `obsolete`/`remove-on-upgrade` conffile states are
  skipped with warnings.
- Control regeneration implements the full `FIELD_TABLE` (116 fields,
  `X[SBC]*-` prefix rules) and `HashCore` ordering: CTRL_DEB field
  order first, remaining fields sorted, `.`-escaped continuation
  lines, whitespace-only values dropped.
- Diagnostics replicate perl `die`/`error`/`warning`/`info`: report
  text on stderr except `info` on stdout, exit status from `$!`
  (ENOTTY 25 when the `DPKG_COLORS` probe is the last failing call,
  else 255), ANSI color under `DPKG_COLORS=always`.
- `--generate` uses `File::Temp->newdir` semantics — a
  `dpkg-repack.<pkg>.XXXXXX` dir in cwd, removed unless `--generate`.

## Verification

- `cargo test` — 23 unit tests covering stanza parsing, field
  transfer, conffile matching, status regex, and option splitting.
- Differential harness vs real `dpkg-repack` 1.52: **113/114
  scenarios byte-identical** (stdout/stderr/rc + generated trees)
  across two rounds — option parsing edge cases, `--root` fake-dpkg
  fixtures, diversion/conffile states, X-field transfer, tags,
  multi-package, and full `.deb` builds (validated with
  `dpkg-deb -I`). Sole diff is intentional `--version` branding.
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
- [SigmaOS-dpkg-query](../SigmaOS-dpkg-query)
- [SigmaOS-dpkg-deb](../SigmaOS-dpkg-deb)
- [SigmaOS-dpkg-buildapi](../SigmaOS-dpkg-buildapi)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-repack](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-repack)
