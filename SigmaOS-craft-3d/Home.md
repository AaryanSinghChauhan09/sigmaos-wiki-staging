# SigmaOS-craft-3d

Craft 3D modeling and scene studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-3d](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-3d)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: blender, freecad, openscad) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-3d list` | List candidate applications and install status |
| `sigmaos-craft-3d status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-3d launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-3d)
- [Full component guide](../SigmaOS-craft-3d)
- [SigmaOS Home](../Home)
