# SigmaOS-notification-center

SigmaOS notification-center component - comprehensive notification manager with priority levels and actions.

## Features

- Priority levels (Low, Normal, High, Urgent)
- Notification actions with execution
- Timestamp tracking
- Dismissed and acknowledged states
- Do-not-disturb toggle
- Filtering by priority, application, and undismissed
- JSON persistence at `$XDG_STATE_HOME/sigmaos/notification-center.json`

## Build & Test

```sh
cargo build
cargo test
```

## CLI Usage

```sh
sigmaos-notification-center add <title> <body> <priority> [app]
sigmaos-notification-center remove <id>
sigmaos-notification-center list
sigmaos-notification-center acknowledge <id>
sigmaos-notification-center dismiss <id>
sigmaos-notification-center dnd-on
sigmaos-notification-center dnd-off
sigmaos-notification-center filter-priority <priority>
sigmaos-notification-center filter-app <app>
sigmaos-notification-center filter-undismissed
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-notification-center.md)
- [Sub-wiki home](SigmaOS-notification-center/Home)
- [SigmaOS Home](Home)
