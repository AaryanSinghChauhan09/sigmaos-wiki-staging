# SigmaOS-craft-print

Craft print prepress and color separation studio for SigmaOS

## Overview
Craft print prepress and color separation studio for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: scribus, system-config-printer) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-print list` | List candidate applications and install status |
| `sigmaos-craft-print status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-print launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-print)
- [Full component guide](../SigmaOS-craft-print)
- [SigmaOS Home](../Home)
