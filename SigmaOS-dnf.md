# SigmaOS-dnf

DNF package manager wrapper for SigmaOS (Fedora/RHEL systems).

## Features

- Delegates to the system's `dnf` while tracking installations in SigmaOS state
- Install, remove, search, update, upgrade, info, list, files, clean, autoremove, history
- Package tracking with installation timestamps and release information
- JSON persistence at `$XDG_STATE_HOME/sigmaos/dnf.json`

## CLI

```
sigmaos-dnf install <package>...   Install packages
sigmaos-dnf remove <package>...    Remove packages
sigmaos-dnf search <query>         Search for packages
sigmaos-dnf update                 Update system
sigmaos-dnf upgrade                Upgrade system
sigmaos-dnf info <package>         Show package info
sigmaos-dnf list [query]           List installed packages
sigmaos-dnf files <package>        List package files
sigmaos-dnf clean                  Clean package cache
sigmaos-dnf autoremove             Remove unused dependencies
sigmaos-dnf history                 Show transaction history
```

## See Also
- [Registry entry](Component-SigmaOS-dnf)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-apt](SigmaOS-apt.md)
- [SigmaOS-emerge](SigmaOS-emerge.md)
