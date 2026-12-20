# SigmaOS-craft-photo

Craft raster photo retouching studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-photo](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-photo)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: darktable, rawtherapee, gimp) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-photo list` | List candidate applications and install status |
| `sigmaos-craft-photo status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-photo launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-photo)
- [Full component guide](../SigmaOS-craft-photo)
- [SigmaOS Home](../Home)
