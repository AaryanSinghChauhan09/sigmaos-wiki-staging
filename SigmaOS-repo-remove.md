# SigmaOS-repo-remove

Remove packages from a local pacman repository.

## Overview

SigmaOS-repo-remove is a package management component that removes packages from a local pacman repository. It removes package files and updates the repository database, allowing you to maintain local package repositories.

Inspired by Arch Linux `repo-remove` from `pacman-contrib`.

## Features

- **Package removal**: Remove .pkg.tar.zst packages from repository
- **Database update**: Automatically update repo.db
- **Custom paths**: Support for custom repository locations
- **Verbose output**: Detailed operation information

## Installation

```bash
./tools-sigmaos.sh install
```

## Usage

```bash
# Remove single package
sigmaos-repo-remove /path/to/package.pkg.tar.zst

# Remove multiple packages
sigmaos-repo-remove pkg1.pkg.tar.zst pkg2.pkg.tar.zst

# Custom repository path
sigmaos-repo-remove --repo /custom/repo package.pkg.tar.zst
```

## Options

| Option | Description |
|--------|-------------|
| `-r, --repo <path>` | Repository directory (default: /srv/repo) |
| `-d, --dbpath <path>` | Package database path |
| `-v, --verbose` | Verbose output |
| `-h, --help` | Show this help |

## See Also
- [Registry entry](Component-SigmaOS-repo-remove)

- [SigmaOS-pacman](SigmaOS-pacman.md) - Pacman wrapper
- [SigmaOS-repo-add](SigmaOS-repo-add.md) - Add packages to repository
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md) - pacman-contrib utilities
