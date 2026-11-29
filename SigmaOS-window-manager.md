# SigmaOS-window-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS window manager — Wayland-compatible tiling/floating window management with workspace and window state, persisted as JSON.

## Architecture
- **Language / Runtime:** `rust`
- **Key types:** `WindowManager`, `Workspace`, `Window`, `WindowLayout`, `Config`, `WindowManagerComponent`

## Commands

```sh
usage: sigmaos-window-manager <command> [args]
commands:
  run                          start the window manager service
  status                       service status
  health                       health check
  workspaces                   list workspaces
  ws add <id> <name> [layout]
  ws remove <id>
  ws switch <id>
  win add <ws-id> <win-id> <title>
  win remove <ws-id> <win-id>
  layout <ws-id> <tiling|floating|fullscreen>
  config                       show effective config
  path                         state file path
```

State persists at `$XDG_STATE_HOME/sigmaos/window-manager.json`.

## Links
- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-window-manager)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)
