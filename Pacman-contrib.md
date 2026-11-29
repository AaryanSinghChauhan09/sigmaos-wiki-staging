# SigmaOS-pacman-contrib

Extra package-management utilities for SigmaOS, inspired by Arch Linux
`pacman-contrib`.

## Overview

`sigmaos-pacman-contrib` collects the small maintenance tools that
complement the main package manager: orphan detection, missing
dependency checks, package verification, and update checks.

## Usage

```bash
sigmaos-pacman-contrib <command>
```

## Commands

| Command | Description |
|---------|-------------|
| `verify` | Check every installed package has a file list |
| `orphans` | List installed packages nothing depends on |
| `missingdeps` | Find installed packages with unresolvable deps |
| `checkupdates` | Show pending updates (delegates to `sigmaos-checkupdates`) |

## Details

- `orphans` computes installed names minus the set of depended-upon
  names, stripping version constraints (`foo>=1.0` → `foo`). Review
  results with `sigmaos-pacman -Rs <pkg>` before removing.
- `missingdeps` exits non-zero when gaps are found.
- The database lives at `$SIGMAOS_PKG_DB/packages.json`
  (default `/var/lib/sigmaos/pkg`).

Requires `jq`.

## See Also

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-pacsearch](SigmaOS-pacsearch.md)
- [SigmaOS-checkupdates](SigmaOS-checkupdates.md)
- [SigmaOS-pkg-solver](https://github.com/AaryanSinghChauhan09/SigmaOS-pkg-solver)
