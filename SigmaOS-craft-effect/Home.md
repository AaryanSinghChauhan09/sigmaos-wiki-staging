# SigmaOS-craft-effect

Craft visual effects and compositing engine for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-effect](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-effect)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: kdenlive, openshot-qt, pitivi) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-effect list` | List candidate applications and install status |
| `sigmaos-craft-effect status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-effect launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-effect)
- [Full component guide](../SigmaOS-craft-effect)
- [SigmaOS Home](../Home)
