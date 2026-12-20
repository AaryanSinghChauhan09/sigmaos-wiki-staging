# SigmaOS-dpkg-shlibdeps

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-shlibdeps — dpkg-shlibdeps-compatible shared library dependency resolver: analyses ELF binaries, resolves NEEDED libs via shlibs/symbols files, writes shlibs:Depends into debian/substvars + .deb overlay packaging
`dpkg-shlibdeps.pl` (dpkg 1.22.6ubuntu6.6). Analyses ELF binaries for
`DT_NEEDED` entries, resolves each soname through the local shlibs file
(`-L`), the package `.symbols` file, package `shlibs` files, and the dpkg
info database; emits the strongest dependency per soname and writes the
result into `debian/substvars` (default `shlibs:Depends`, atomic
temp+rename) or stdout with `-O`.

## Implementation notes (parity-verified)

- `src/lib.rs` is a line-level port of the Perl tool and its
  `Dpkg::Shlibs` / `Dpkg::Shlibs::SymbolFile` / `Dpkg::Substvars` /
  `Dpkg::Deps` modules: perl-style dep AST (Simple/AND/OR,
  `build_dep`, `reduce_restrictions`), the `%exec` analysis map,
  `#MINVER#` first-occurrence templating, substvars `?=` optional vars,
  and `$!` errno parity so `die`-style failures exit with the same
  status as the real tool (e.g. 2 on ENOENT/ENOTTY paths, 25 when no
  errno is pending).
- `src/main.rs` replicates the Perl `GetOptions` semantics: `-e`
  executable specs (repeatable), `-d<field>` dependency fields
  (warning-only for unknown names), `-p<substvar>` prefixes, `-x`
  exclusions, `-t` package type, `-l` library dirs, `-T` substvars file,
  `--warnings=0..7`, `--ignore-missing-info`, `--admindir`, `--version`.
- Package lookup shells out to real `dpkg-query --search` /
  `--control-path` so the live dpkg database is authoritative.
- Depends on `sigmaos-dpkg-shlibs` (ELF/objdump + symbol/shlibs file
  parsing) and `sigmaos-dpkg` (deb control parsing).

## Verification

- `cargo test`: 10 AAA CLI integration tests green.
- `cargo clippy --all-targets -- -D warnings` and `cargo fmt --check` clean.
- Differential vs Ubuntu `dpkg-shlibdeps` 1.22.6ubuntu6.6 on a fixture
  package (`$ORIGIN` RPATH binary + `debian/{control,mypkg.shlibs,
  mypkg.symbols}` + real `/lib` + `/var/lib/dpkg/info`): **29/32 cases
  byte-identical** across stdout, stderr, and exit codes. Remaining diffs:
  `--version` (intentional SigmaOS branding) and `-vv`/`-vvv` debug line
  ordering (perl hash iteration order vs deterministic sorted order).

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibdeps](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibdeps)

## See Also

- [Registry entry](Component-SigmaOS-dpkg-shlibdeps.md)
- [Sub-wiki home](SigmaOS-dpkg-shlibdeps/Home)
- [SigmaOS Home](Home)
