# SigmaOS-tauri

Tauri desktop webview application runtime for SigmaOS

## Overview
SigmaOS Tauri desktop webview runtime — app discovery and toolchain management

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-tauri <command> [args]
commands:
  info                        toolchain status
  apps [dir...]               discover Tauri apps (default search dirs)
  dev <app-dir> [args...]     cargo tauri dev in app dir
  build <app-dir> [args...]   cargo tauri build in app dir
  tauri [args...]             passthrough to cargo-tauri
```

Binary: `sigmaos-tauri`

## See Also
- [Registry entry](../Component-SigmaOS-tauri)
- [Full component guide](../SigmaOS-tauri)
- [SigmaOS Home](../Home)
