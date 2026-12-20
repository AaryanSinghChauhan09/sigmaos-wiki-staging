# SigmaOS-flatpak

> **Status:** registry-declared component — repository not yet published; this page documents planned scope.

Flatpak package manager for SigmaOS — a Rust CLI that wraps the
`flatpak` command with SigmaOS-native subcommands and tracks installed
applications in the SigmaOS solver database.

## Features

| Command | Description |
|---------|-------------|
| `install <app> [--user\|--system]` | Install from Flathub |
| `remove <app> [--user\|--system]` | Uninstall an application |
| `update [app]` | Update all apps, or a single app |
| `list` | List installed applications |
| `search <query>` | Search Flathub |
| `info <app>` | Show application info |
| `permissions <app>` | Show/manage permissions |
| `runtimes` | List installed runtimes |
| `remotes` | List configured remotes |
| `add-remote <url> [name]` | Add a Flatpak remote |
| `remove-remote <name>` | Remove a remote |
| `repair` | Repair user + system installs |
| `uninstall-unused` | Remove unused runtimes |

## Behavior

- `install` pulls from the `flathub` remote; `--user`/`--system` select
  the installation scope (system is the default).
- On successful install/remove the app is recorded in the SigmaOS
  solver DB via `sigmaos-pkg-solver` when it is on `PATH`.
- Exit codes: `0` success, `1` failure, `2` usage error.

## See Also
- [Registry entry](Component-SigmaOS-flatpak)

- [[SigmaOS-pkg-solver]]
- [[SigmaOS-pm]]
- [[SigmaOS-yay]]
