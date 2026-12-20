# SigmaOS-craft-film

Craft non-linear video editing studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-film](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-film)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: kdenlive, openshot-qt, pitivi, flowblade) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-film list` | List candidate applications and install status |
| `sigmaos-craft-film status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-film launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-film)
- [Full component guide](../SigmaOS-craft-film)
- [SigmaOS Home](../Home)
