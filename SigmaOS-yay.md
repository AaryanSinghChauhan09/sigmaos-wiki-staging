# SigmaOS-yay

AUR package manager helper for SigmaOS.

## Features

- **AUR Package Management**: Add, remove, list AUR packages
- **Build Environments**: Chroot, container, direct build support
- **Installation Tracking**: Mark packages as installed with timestamps
- **Package Metadata**: Version, description, build directory tracking
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/yay.json`

## CLI

```
sigmaos-yay add <name> <version> <description>
sigmaos-yay remove <name>
sigmaos-yay list
sigmaos-yay install <name>
sigmaos-yay build-env <env>
sigmaos-yay path
```

## See Also
- [Registry entry](Component-SigmaOS-yay)

- [SigmaOS-aur](SigmaOS-aur.md)
- [SigmaOS-aurutils](SigmaOS-aurutils.md)
- [SigmaOS-pacman](SigmaOS-pacman.md)
