# SigmaOS-arch-repo-add

Add Arch Linux repositories to pacman.conf.

## Description

SigmaOS component for managing Arch Linux package repositories in pacman.conf. Provides CLI commands to add, remove, list, and render repository configurations.

## Features

- Repository management with multiple servers
- SigLevel configuration (Never, Optional, Required, Package, Database)
- Enable/disable repositories
- Render pacman.conf snippets
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-repo-add.json` — written atomically (temp file + rename) with owner-only `0600` permissions

## Usage

```bash
# Add a repository
sigmaos-arch-repo-add add core core https://archlinux.org/$repo/os/$arch

# List repositories
sigmaos-arch-repo-add list

# Render pacman.conf snippet
sigmaos-arch-repo-add render

# Remove a repository
sigmaos-arch-repo-add remove core
```

## Commands

- `add <id> <name> <server>...` - Add a repository with one or more servers
- `remove <id>` - Remove a repository by ID
- `list` - List all repositories
- `render` - Render pacman.conf snippet
- `path` - Show state file path

## Configuration

The component stores its state in `$XDG_STATE_HOME/sigmaos/arch-repo-add.json` (typically `~/.local/state/sigmaos/arch-repo-add.json`). This can be overridden with the `SIGMAOS_ARCH_REPO_FILE` environment variable.

## See Also

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-reflector](SigmaOS-reflector.md)
- [SigmaOS-mkinitcpio](SigmaOS-mkinitcpio.md)
