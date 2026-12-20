# SigmaOS-pkgstats

Package statistics and reporting tool for SigmaOS, inspired by Arch
Linux package-query workflows.

## Overview

`sigmaos-pkgstats` gathers system, package, and repository statistics
from `pacman` and can export them as text, JSON, or CSV.

## Usage

```bash
sigmaos-pkgstats [options]
```

## Options

| Option | Description |
|--------|-------------|
| `-s, --summary` | Summary statistics (default view) |
| `-d, --detailed` | System + packages + repos + top/orphans/updates |
| `-r, --repos` | Package counts per repository |
| `-t, --top [N]` | Top N packages by installed size |
| `-o, --orphans` | Orphaned packages list |
| `-u, --updates` | Available updates |
| `-e, --export <file>` | Export statistics to a file |
| `-f, --format <fmt>` | Export format: `text`, `json`, `csv` |
| `-v, --verbose` | Verbose output |

## Examples

```bash
sigmaos-pkgstats --summary
sigmaos-pkgstats --detailed
sigmaos-pkgstats --repos
sigmaos-pkgstats --top 20
sigmaos-pkgstats --orphans
sigmaos-pkgstats --export stats.json --format json
```

## See Also
- [Registry entry](Component-SigmaOS-pkgstats)

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-paclist](SigmaOS-paclist.md)
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md)
