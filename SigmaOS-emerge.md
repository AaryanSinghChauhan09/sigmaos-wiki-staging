# SigmaOS-emerge

Emerge package manager wrapper for SigmaOS (Gentoo systems).

## Features

- Delegates to the system's `emerge` while tracking installations in SigmaOS state
- Install, remove, search, sync, update, info, list, check, files, depclean
- Package tracking with installation timestamps and slot information
- JSON persistence at `$XDG_STATE_HOME/sigmaos/emerge.json`

## CLI

```
sigmaos-emerge install <package>...   Install packages
sigmaos-emerge remove <package>...    Remove packages
sigmaos-emerge search <query>         Search for packages
sigmaos-emerge sync                   Sync portage tree
sigmaos-emerge update                 Update system
sigmaos-emerge info <package>         Show package info
sigmaos-emerge list [query]           List installed packages
sigmaos-emerge check [package]        Check system consistency
sigmaos-emerge files <package>        List package files
sigmaos-emerge depclean               Remove unused dependencies
```

## See Also
- [Registry entry](Component-SigmaOS-emerge)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-apt](SigmaOS-apt.md)
- [SigmaOS-xbps](SigmaOS-xbps.md)
