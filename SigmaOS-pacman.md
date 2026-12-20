# SigmaOS-pacman

Pacman package manager wrapper for SigmaOS (Arch-based systems).

## Features

- Delegates to the system's `pacman` while tracking installations in SigmaOS state
- Install, remove, search, update, sync, info, list, files, foreign, native, clean
- Package tracking with installation timestamps
- JSON persistence at `$XDG_STATE_HOME/sigmaos/pacman.json`

## CLI

```
sigmaos-pacman install <package>...   Install packages
sigmaos-pacman remove <package>...    Remove packages
sigmaos-pacman search <query>         Search for packages
sigmaos-pacman update                 Update system
sigmaos-pacman sync                   Sync package databases
sigmaos-pacman info <package>         Show package info
sigmaos-pacman list [query]           List installed packages
sigmaos-pacman files <package>        List package files
sigmaos-pacman foreign                 List foreign (AUR) packages
sigmaos-pacman native                  List native (repo) packages
sigmaos-pacman clean                  Clean package cache
```

## See Also
- [Registry entry](Component-SigmaOS-pacman)

- [SigmaOS-apt](SigmaOS-apt.md)
- [SigmaOS-dnf](SigmaOS-dnf.md)
- [SigmaOS-emerge](SigmaOS-emerge.md)
