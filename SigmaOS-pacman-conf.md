# SigmaOS-pacman-conf

Pacman configuration management for SigmaOS.

## Features

- **Repository Management**: Add, remove, list repositories
- **SigLevel**: Never, Optional, Required, Package, Database, DatabaseOptional
- **Configuration Options**: Add, remove, list config options
- **Server Mirrors**: Mirror list per repository
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/pacman-conf.json`

## CLI

```
sigmaos-pacman-conf add-repo <name> <siglevel>
sigmaos-pacman-conf remove-repo <name>
sigmaos-pacman-conf list-repos
sigmaos-pacman-conf add-option <key> <value> <section>
sigmaos-pacman-conf remove-option <key>
sigmaos-pacman-conf list-options
sigmaos-pacman-conf path
```

## See Also
- [Registry entry](Component-SigmaOS-pacman-conf)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-reflector](SigmaOS-reflector.md)
