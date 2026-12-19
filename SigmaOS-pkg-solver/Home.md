# SigmaOS-pkg-solver

- Full component guide: [SigmaOS-pkg-solver](../SigmaOS-pkg-solver)

> pkg-solver

## Status

- **Component**: pkg-solver
- **State**: Implemented — source code present
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-pkg-solver

## Overview

SigmaOS component: **pkg-solver** — backtracking dependency solver
(Apt/edsp-style) split from `sigmaos-pkg-core` per DISTRO_INSPIRATION_PLAN.

- `src/lib.rs` — library implementation
- `src/main.rs` — CLI entry point
- `docs/` — architecture, principles, testing, security docs

## CLI Commands

- `solve` — Compute an install plan for given roots
- `explain` — Show which candidates each root could pick
- `why` — Explain why a package is installed (reverse dependency)
- `list` — List all installed packages
- `info` — Show package details
- `search` — Search packages by name or description
- `add` — Add a package to the repository
- `remove` — Remove a package (like `pacman -R`)

## See Also

- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [sigmaos-wiki-staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging) — centralized wiki planning repository
