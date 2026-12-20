# SigmaOS-repo-add

Add packages to a local pacman repository.

## Overview

SigmaOS-repo-add is a package management component that adds packages to a local pacman repository. It copies package files and updates the repository database, allowing you to create and maintain local package repositories.

Inspired by Arch Linux `repo-add` from `pacman-contrib`.

## Features

- **Package addition**: Add .pkg.tar.zst packages to repository
- **Database update**: Automatically update repo.db
- **GPG signing**: Optional package signing
- **Custom paths**: Support for custom repository locations
- **Verbose output**: Detailed operation information

## Installation

```bash
./tools-sigmaos.sh install
```

## Usage

```bash
# Add single package
sigmaos-repo-add /path/to/package.pkg.tar.zst

# Add multiple packages
sigmaos-repo-add pkg1.pkg.tar.zst pkg2.pkg.tar.zst

# Custom repository path
sigmaos-repo-add --repo /custom/repo package.pkg.tar.zst

# Sign packages
sigmaos-repo-add --sign package.pkg.tar.zst
```

## Options

| Option | Description |
|--------|-------------|
| `-r, --repo <path>` | Repository directory (default: /srv/repo) |
| `-d, --dbpath <path>` | Package database path |
| `-s, --sign` | Sign packages with GPG key |
| `-v, --verbose` | Verbose output |
| `-h, --help` | Show this help |

## Repository Configuration

After adding packages, configure pacman to use the repository:

```ini
# /etc/pacman.conf
[local]
SigLevel = Optional TrustAll
Server = file:///srv/repo
```

## See Also
- [Registry entry](Component-SigmaOS-repo-add)

- [SigmaOS-pacman](SigmaOS-pacman.md) - Pacman wrapper
- [SigmaOS-makepkg](SigmaOS-makepkg.md) - Package builder
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib.md) - pacman-contrib utilities
