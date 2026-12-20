# SigmaOS-pkgfile

File-to-package lookup for SigmaOS, inspired by Arch Linux `pkgfile`.

## Overview

`sigmaos-pkgfile` finds which package owns a file. It maintains a local database of file-to-package mappings and can sync with remote repositories.

## Features

- **File lookup**: Find package that owns a file path
- **Pattern search**: Search by filename glob patterns
- **Local database**: Generate from installed packages
- **Remote sync**: Download updated databases
- **Multi-PM support**: Works with pacman, apt, rpm, etc.

## Usage

```bash
# Find package owning a file
sigmaos-pkgfile /usr/bin/bash

# Search by pattern
sigmaos-pkgfile '*firefox*'

# Update database
sigmaos-pkgfile --update

# List files in a package
sigmaos-pkgfile --list firefox
```

## Options

| Option | Description |
|--------|-------------|
| `-u, --update` | Update the file database |
| `-l, --list` | List all files in a package |
| `-b, --binary` | Search binary packages only |
| `-s, --source` | Search source packages only |
| `--repo <name>` | Search specific repository |

## See Also
- [Registry entry](Component-SigmaOS-pkgfile)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-pm](SigmaOS-pm)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver)
