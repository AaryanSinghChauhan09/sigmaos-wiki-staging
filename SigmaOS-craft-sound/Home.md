# SigmaOS-craft-sound

Craft digital audio workstation for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-sound](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-sound)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: ardour, lmms, audacity, carla) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-sound list` | List candidate applications and install status |
| `sigmaos-craft-sound status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-sound launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-sound)
- [Full component guide](../SigmaOS-craft-sound)
- [SigmaOS Home](../Home)
