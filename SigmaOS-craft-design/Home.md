# SigmaOS-craft-design

Craft UI/UX design studio for SigmaOS

## Overview
Craft UI/UX design studio for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: gimp, inkscape, krita) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-design list` | List candidate applications and install status |
| `sigmaos-craft-design status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-design launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-design)
- [Full component guide](../SigmaOS-craft-design)
- [SigmaOS Home](../Home)
