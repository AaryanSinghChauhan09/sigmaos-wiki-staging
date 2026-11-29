# SigmaOS-makepkg

Package builder for SigmaOS, inspired by Arch Linux `makepkg`.

## Overview

`sigmaos-makepkg` builds packages from PKGBUILD files. It parses PKGBUILD syntax, resolves dependencies, and creates installable packages.

## Features

- **PKGBUILD parser**: Parse Arch-style PKGBUILD files
- **Dependency resolution**: Resolve build and runtime dependencies
- **Package creation**: Create .pkg.tar.zst packages
- **Integrity checking**: Verify source checksums
- **Multi-arch**: Support x86_64 and ARM architectures

## Usage

```bash
# Build a package from PKGBUILD
cd /path/to/pkgbuild
sigmaos-makepkg

# Build with options
sigmaos-makepkg --syncdeps --noconfirm

# Install built package
sigmaos-makepkg --install
```

## Options

| Option | Description |
|--------|-------------|
| `-s, --syncdeps` | Install missing dependencies |
| `-i, --install` | Install package after build |
| `--noconfirm` | Skip confirmation prompts |
| `-c, --clean` | Clean up after build |
| `-f, --force` | Overwrite existing package |

## PKGBUILD Format

```bash
pkgname=mypackage
pkgver=1.0.0
pkgrel=1
pkgdesc="My package description"
arch=('x86_64')
url="https://example.com"
license=('MIT')
source=("https://example.com/mypackage-${pkgver}.tar.gz")
sha256sums=('abc123...')

build() {
    cd "mypackage-${pkgver}"
    make
}

package() {
    cd "mypackage-${pkgver}"
    make install DESTDIR="$pkgdir"
}
```

## See Also
- [[SigmaOS-pacman]]
- [[SigmaOS-pkg-solver]]
- [[SigmaOS-aurutils]]
