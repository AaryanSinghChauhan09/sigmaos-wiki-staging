# SigmaOS-paclist

Package listing tool for SigmaOS, inspired by Arch Linux `paclist`
(pacman-contrib).

## Overview

`sigmaos-paclist` lists installed packages organized by repository and
supports filters for foreign (AUR/local), explicit, dependency-only,
and orphaned packages. Queries run through `pacman -Q`/`-Qi`.

## Usage

```bash
sigmaos-paclist [options] [repo]
```

## Options

| Option | Description |
|--------|-------------|
| `repo` (positional) | List packages from one repository only |
| `-r, --repo <name>` | Same, explicit form |
| `-f, --foreign` | Only foreign (AUR/local) packages |
| `-e, --explicit` | Only explicitly installed packages |
| `-d, --deps` | Only dependency-installed packages |
| `-o, --orphans` | Only orphaned packages |
| `-n, --native` | Only native repository packages |
| `-v, --verbose` | Verbose output |

## Examples

```bash
sigmaos-paclist              # all packages grouped by repo
sigmaos-paclist core         # one repository
sigmaos-paclist --foreign    # AUR/local packages
sigmaos-paclist --explicit   # user-installed packages
sigmaos-paclist --orphans    # packages nothing requires
sigmaos-paclist --deps       # pulled in as dependencies
```

## See Also
- [Registry entry](Component-SigmaOS-paclist)

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md)
- [SigmaOS-pkgstats](SigmaOS-pkgstats.md)
