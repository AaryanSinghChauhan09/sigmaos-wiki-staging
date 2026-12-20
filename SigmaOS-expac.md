# SigmaOS-expac

Package query tool for SigmaOS, inspired by Arch Linux `expac`.

## Overview

`sigmaos-expac` extracts information from package databases using custom format strings, similar to Arch's `expac`.

## Features

- **Custom formatting**: Extract specific package fields
- **Database querying**: Query installed or available packages
- **Scriptable output**: Designed for scripting and automation
- **Flexible filters**: Filter by repo, arch, or other criteria

## Usage

```bash
# List all installed packages with versions
sigmaos-expac '%n %v' --installed

# Query repository packages
sigmaos-expac '%n %v %d' --repo core

# Custom format with dependencies
sigmaos-expac '%n\t%v\t%l' --installed
```

## Format Specifiers

| Specifier | Description |
|-----------|-------------|
| `%n` | Package name |
| `%v` | Package version |
| `%r` | Package release |
| `%d` | Description |
| `%l` | License |
| `%a` | Architecture |
| `%D` | Dependencies |
| `%o` | Origin repo |

## See Also
- [Registry entry](Component-SigmaOS-expac)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver)
- [SigmaOS-pkgfile](SigmaOS-pkgfile)
