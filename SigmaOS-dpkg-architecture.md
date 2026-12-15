# SigmaOS-dpkg-architecture

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview

SigmaOS component `dpkg-architecture` — a faithful Rust port of the
reference `dpkg-architecture` perl script and `Dpkg::Arch` module
(dpkg 1.22.x). Resolves build, host, and target architecture names,
GNU tuples, multiarch paths, ABI attributes, and architecture
wildcard filters.

## Usage

```bash
dpkg-architecture [options] [command]
```

## Commands

- `-l`/`--list` (default), `-L`/`--list-known`,
  `-e`/`--equal <arch>`, `-i`/`--is <arch-wildcard>`,
  `-q`/`--query <var>`, `-s`/`--print-set`, `-u`/`--print-unset`,
  `-c`/`--command <cmd>`, `-?`/`--help`, `--version`.

## Options

- `-a`/`--host-arch`, `-t`/`--host-type`, `-A`/`--target-arch`,
  `-T`/`--target-type`, `-W`/`--match-wildcard`, `-B`/`--match-bits`,
  `-E`/`--match-endian`, `--print-format shell|make`, `-f`/`--force`.

## Implementation notes

- Full `Dpkg::Arch` port: `get_raw_build_arch` (`dpkg
  --print-architecture` via perl-qx semantics), `get_raw_host_arch`
  (`$CC -dumpmachine` → `gnutriplet_to_debtuple` →
  `debtuple_to_debarch`, native fallback with warnings),
  `debarch_to_debtuple`/`debtuple_to_debarch` (tupletable with
  `<cpu>` expansion), `debarch_to_gnutriplet`, `debarch_to_abiattrs`
  (abitable/cpubits/cpuendian), `debarch_to_multiarch` (i[4567]86 →
  i386 rule), `debarch_eq`/`debarch_is`/`debwildcard_to_debtuple`,
  `get_valid_arches` (@os × @cpu order).
- Tables load from `$DPKG_DATADIR` (default `/usr/share/dpkg`):
  cputable/ostable/abitable/tupletable with row-order preservation,
  `#` comments, and the perl-regex subset used by arch data.
- `-c` exec replicates perl semantics: a single scalar containing
  shell metacharacters (empirically verified set) runs via `sh -c`;
  otherwise it is split on perl `split ' '` whitespace and execvp'd.
  `@ENV{keys %v} = values %v` stores undef as empty string (tied-%ENV
  semantics). Whitespace-only commands fail with an empty errno.
- Diagnostics replicate perl `die`/`warning`/uninit-value reports
  with upstream file/line numbers (script + Arch.pm), `$!`-based exit
  statuses, and `DPKG_COLORS` handling.
- Env vars satisfy requested variables unless `-f`; `-e`/`-i` reduce
  the request to `DEB_HOST_ARCH` only; last action option wins.

## Verification

- `cargo test` — 6 integration tests.
- Differential harness vs real `dpkg-architecture` 1.22.6: **375/375
  scenarios byte-identical** (stdout/stderr/rc) across four rounds —
  all commands, option/env combinations, `-c` exec edge cases
  (metachars, whitespace, env propagation, exit codes/signals),
  `DPKG_DATADIR` custom tables (regex dialect, `<cpu>` expansion,
  duplicate keys, missing/malformed tables), and uninit-warning
  fidelity. `-c env` ordering needed sorted comparison — perl hash
  randomization makes it differ even real-vs-real.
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
- [SigmaOS-dpkg-shlibs](../SigmaOS-dpkg-shlibs)
- [SigmaOS-dpkg-buildapi](../SigmaOS-dpkg-buildapi)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture)
