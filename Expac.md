# SigmaOS-expac

Package query and formatting tool for SigmaOS, inspired by Arch Linux `expac`.

## Overview

`sigmaos-expac` extracts fields from the SigmaOS package database
(`$SIGMAOS_PKG_DB/packages.json`, default `/var/lib/sigmaos/pkg`)
using expac-style format strings — designed for scripting and
pipeline use.

## Usage

```bash
sigmaos-expac <format> [--installed] [--repo <name>] [pattern]
```

## Format Specifiers

| Specifier | Field |
|-----------|-------|
| `%n` | package name |
| `%v` | version |
| `%r` | release |
| `%d` | description |
| `%l` | license |
| `%a` | architecture |
| `%D` | dependencies (comma-separated) |
| `%o` | origin repository |
| `%%` | literal percent |

`\t` and `\n` escapes are supported for tab/newline separators.

## Examples

```bash
sigmaos-expac '%n %v' --installed
sigmaos-expac '%n\t%v\t%l' --repo core
sigmaos-expac '%n: %d' 'browser|editor'
sigmaos-expac --fields    # list specifiers
```

`--installed` filters to packages marked installed (when the database
tracks install state). `pattern` is a regex matched against names.

Requires `jq`.

## See Also

- [SigmaOS-pacman](https://github.com/AaryanSinghChauhan09/SigmaOS-pacman)
- [SigmaOS-pacsearch](SigmaOS-pacsearch.md)
- [SigmaOS-pkg-solver](https://github.com/AaryanSinghChauhan09/SigmaOS-pkg-solver)
- [SigmaOS-namcap](SigmaOS-namcap.md)
