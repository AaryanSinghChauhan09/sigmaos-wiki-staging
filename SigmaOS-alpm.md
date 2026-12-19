# SigmaOS-alpm

Arch Linux Package Management library core for SigmaOS — the engine
layer beneath `sigmaos-pacman`.

## Features

- **vercmp**: Arch-style version comparison — epoch prefixes, `~`
  pre-release sorting, numeric-vs-alpha segment comparison, pkgrel
- **Package metadata**: parsers for repo `desc` files (`%FIELD%`
  format) and installed `.PKGINFO` (`key = value`) into `PackageMeta`
- **Dependency specs**: versioned specs (`foo>=1.2`, `bar=3.0-1`,
  `baz<2`) with `provides`-aware satisfaction checks
- **Sync DB**: multi-repo package index with best-candidate selection
  by vercmp across repos
- **Transaction planning**: dependency-ordered install plans with
  cycle detection (`AlpmError::Cycle`) and missing-dep fail-fast

## Design

Pure library crate — no I/O, no process spawning. `sigmaos-pacman`
consumes `SyncDb`/`plan_install` to drive real transactions; hooks and
downloads stay in the frontend. Follows the layered mechanism/policy
split: ALPM decides *what* to do, pacman decides *how*.

## Testing

`cargo test` — 10 AAA tests covering vercmp edge cases, both metadata
formats, dep-spec parsing, provides resolution, ordering, cycles.

## See Also

- [Registry entry](Component-SigmaOS-alpm.md)
- [Sub-wiki home](SigmaOS-alpm/Home)
- [SigmaOS Home](Home)
