# SigmaOS-dpkg-query

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
`dpkg-query(1)`-compatible read-only queries against a dpkg admindir.
Ports the upstream pkg-hash/pkg-spec model: per-argument singleton
resolution (with the Ubuntu ambiguous-name → native-arch rewrite),
pkgset creation for every dependency name (including phantom `un`
rows in `-l`/`-W` pattern output), installed/available arch-slot
adoption, and `pkg_format`/`--showformat` field templates.

Full action surface: `-l/--list` aligned table with three-letter
status abbreviations and the `Desired=/Status=/Err?=` header,
`-W/--show` with `--showformat` (`${binary:Package}`,
`${source:Package}`, `${db:Status-*}`, `db-fsys:` fields, `\n`/`\t`
escapes, width/justify syntax, `Multi-Arch: same` arch qualification,
`pnaw_nonambig` arch display rules), `-s/--status` verbatim stanzas
with per-arg interleaved errors, `-S/--search` glob-aware pathname
ownership over the fsys hash in pkg-hash + FIEMAP physical-offset
order, `-L/--listfiles` with `diverted by <pkg> to:` annotations,
`-c/--control-path`, `--control-list`, `--control-show`,
`-p/--print-avail`, `--admindir`, `--load-avail`,
`--showformat`, `--help`, `--version`.

## Verification
Differential-tested vs Ubuntu `dpkg-query` 1.22.6ubuntu6.6 across
~500 option/database combinations on synthetic fixtures and the real
`/var/lib/dpkg` — stdout, stderr, and exit codes match except the
intentional SigmaOS `--version` branding. 14 tests (4 unit + 10 AAA
integration).

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-query)
- [SigmaOS-dpkg-deb](SigmaOS-dpkg-deb.md) — `.deb` archive tool
- [SigmaOS-dpkg](SigmaOS-dpkg.md) — package manager core
- [SigmaOS Home](Home)

---
Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-query](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-query)
