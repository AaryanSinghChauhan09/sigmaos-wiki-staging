# SigmaOS-pm

**Category:** Packaging | **Language:** Bash | **License:** GPL-3.0-or-later | **Status:** Stable

## Purpose

Universal package manager dispatcher for SigmaOS. Detects the host package manager and delegates commands while tracking installs in the SigmaOS solver database.

## Features

- **Auto-detection** — Detects pacman, apt-get, dnf, zypper, xbps-install, pkg_add, emerge
- **Unified commands** — `install`, `remove`, `update`, `search`, `info`, `list`
- **Solver integration** — Tracks installs in SigmaOS package solver DB
- **Health check** — `doctor` command verifies package manager availability

## Usage

```bash
sigmaos-pm install firefox
sigmaos-pm update
sigmaos-pm search kernel
sigmaos-pm which
sigmaos-pm doctor
```

## See Also

- [SigmaOS-pkg-solver](SigmaOS-pkg-solver) — Dependency solver
- [SigmaOS-pkg-core](SigmaOS-pkg-core) — Package database
- [SigmaOS-system-profile](SigmaOS-system-profile) — Declarative configuration
