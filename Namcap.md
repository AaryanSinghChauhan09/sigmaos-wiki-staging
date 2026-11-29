# SigmaOS-namcap

Package linting and analysis tool for SigmaOS, inspired by Arch Linux
`namcap`.

## Overview

`sigmaos-namcap` performs static checks on PKGBUILD files and runtime
checks on packages recorded in the SigmaOS package database.

## Usage

```bash
sigmaos-namcap lint <PKGBUILD>   # static PKGBUILD checks
sigmaos-namcap check <pkg>       # database package check
sigmaos-namcap report <pkg>      # detailed package report
```

## `lint` checks

- Required fields: `pkgname`, `pkgver`, `pkgrel`, `pkgdesc`, `arch`,
  `license`, `source`, `sha256sums`
- `arch` sanity (must include `x86_64`, `any`, or `$CARCH`)
- `custom` licenses require an `install` file for the license text
- `build()` present implies non-empty `makedepends`
- `pkgver` must not contain `-` (that is `pkgrel`'s job)

## `check` verifies

- All dependencies resolve in the database (version constraints like
  `foo>=1.0` are stripped before lookup)
- No file-list conflicts with other packages
- Description, license, and file list are present

## `report` prints

Name, version, description, license, arch, repo, install state,
dependency list, file count, and size in a structured format.

Requires `jq` for `check`/`report`.

## See Also

- [SigmaOS-makepkg](https://github.com/AaryanSinghChauhan09/SigmaOS-makepkg)
- [SigmaOS-expac](SigmaOS-expac.md)
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md)
