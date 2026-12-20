# SigmaOS-pacsearch

Enhanced package search for SigmaOS, inspired by Arch Linux `pacsearch`
(pacman-contrib).

## Overview

`sigmaos-pacsearch` wraps `pacman -Ss`/`-Si` with pretty colorized
output and falls back to the SigmaOS JSON package database when
pacman is unavailable.

## Usage

```bash
sigmaos-pacsearch [options] <query>
```

## Options

| Option | Description |
|--------|-------------|
| `-i, --info` | Show detailed info per matching package |
| `-d, --desc` | Search descriptions |
| `-f, --files` | Search package file lists |
| `-a, --all` | Search all repositories |
| `-c, --color` / `-n, --no-color` | Toggle color output |
| `-v, --verbose` | Verbose output |

## Examples

```bash
sigmaos-pacsearch firefox
sigmaos-pacsearch --info firefox
sigmaos-pacsearch --desc "web browser"
sigmaos-pacsearch --all --color chromium
```

## Fallback

With no `pacman` on PATH, searches run against
`$SIGMAOS_PKG_DB/packages.json` via `jq` (name regex or
case-insensitive description match). `--info` prints full records.

## See Also
- [Registry entry](Component-SigmaOS-pacsearch)

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-expac](SigmaOS-expac.md)
- [SigmaOS-pkg-solver](https://github.com/AaryanSinghChauhan09/SigmaOS-pkg-solver)
