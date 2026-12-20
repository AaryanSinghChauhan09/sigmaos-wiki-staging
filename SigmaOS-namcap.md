# SigmaOS-namcap

Package checker for SigmaOS, inspired by Arch Linux `namcap`.

## Overview

`sigmaos-namcap` analyzes built packages for common mistakes and policy violations, similar to Arch's `namcap` (Name Check Analysis Package Checker).

## Features

- **Dependency checking**: Verify dependencies are correct
- **File permission checking**: Check for proper file permissions
- **Scriptlet validation**: Validate install/remove scripts
- **Policy compliance**: Check against packaging policies

## Usage

```bash
# Check a package
sigmaos-namcap /path/to/package.pkg.tar.zst

# Check with verbose output
sigmaos-namcap -v /path/to/package.pkg.tar.zst

# Check specific rules
sigmaos-namcap --rules deps,scripts /path/to/package.pkg.tar.zst
```

## Checks Performed

- **Dependencies**: Missing or unnecessary dependencies
- **Permissions**: Incorrect file ownership or permissions
- **Scripts**: Invalid install/remove scriptlets
- **Files**: Forbidden files or directories
- **Metadata**: Missing or incorrect package metadata

## See Also
- [Registry entry](Component-SigmaOS-namcap)
- [SigmaOS-makepkg](SigmaOS-makepkg)
- [SigmaOS-pacman-contrib](SigmaOS-pacman-contrib)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver)
