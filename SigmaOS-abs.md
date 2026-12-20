# SigmaOS-abs

Arch-style repository build orchestrator — plans build order for a tree of PKGBUILDs.

## Purpose

Scan a package-repository tree, extract metadata from each `PKGBUILD`
(pkgname, pkgbase, pkgver, depends, makedepends, checkdepends), resolve
intra-repo dependencies, and emit a deterministic topological build
order (Kahn's algorithm, lexicographic tie-break). Detects duplicate
pkgnames and dependency cycles; external deps are ignored.

## API

- `scan_repo(root)` — recursive PKGBUILD discovery + parsing
- `parse_pkgbuild(path, text)` — scalar/array extraction
- `build_order(&[Pkgbuild])` → `BuildPlan { order, roots }`
- `plan_repo(root)` — scan + plan convenience

## See Also
- [Registry entry](Component-SigmaOS-abs)

- [SigmaOS-pacman](SigmaOS-pacman) — package manager consuming built packages
- [SigmaOS-alpm](SigmaOS-alpm) — low-level package library
- [SigmaOS-makepkg](SigmaOS-makepkg) — single-package build
