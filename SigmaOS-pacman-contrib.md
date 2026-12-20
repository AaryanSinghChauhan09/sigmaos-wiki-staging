# SigmaOS-pacman-contrib

pacman-contrib utilities for SigmaOS, inspired by Arch Linux `pacman-contrib`.

## Overview

`sigmaos-pacman-contrib` provides additional utilities that extend pacman's functionality, similar to Arch's `pacman-contrib` package.

## Features

- **Package analysis**: Analyze package contents and dependencies
- **Database utilities**: Query and manage pacman databases
- **File operations**: Extract, list, and verify package contents
- **Integration**: Works with SigmaOS package management tools

## Included Tools

- `paccheck` - Check for common packaging mistakes
- `pacman-key` - GPG key management for packages
- `repo-add` - Add packages to a local repository
- `repo-remove` - Remove packages from a local repository
- `pacdiff` - Compare pacnew/pacsave files
- `paclist` - List installed packages by repo

## Usage

```bash
# Check package for issues
sigmaos-pacman-contrib paccheck /path/to/package.pkg.tar.zst

# List packages from specific repo
sigmaos-pacman-contrib paclist core

# Compare config files
sigmaos-pacman-contrib pacdiff
```

## See Also
- [Registry entry](Component-SigmaOS-pacman-contrib)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-makepkg](SigmaOS-makepkg)
- [SigmaOS-namcap](SigmaOS-namcap)
