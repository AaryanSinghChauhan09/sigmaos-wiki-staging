# SigmaOS-craft-ani

Craft 2D/3D animation studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-ani](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-ani)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: pencil2d, krita, synfigstudio) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-ani list` | List candidate applications and install status |
| `sigmaos-craft-ani status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-ani launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-ani)
- [Full component guide](../SigmaOS-craft-ani)
- [SigmaOS Home](../Home)
