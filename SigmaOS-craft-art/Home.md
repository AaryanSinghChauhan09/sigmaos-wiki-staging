# SigmaOS-craft-art

Craft digital painting and illustration studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-art](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-art)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: gimp, krita, mypaint) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-art list` | List candidate applications and install status |
| `sigmaos-craft-art status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-art launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-art)
- [Full component guide](../SigmaOS-craft-art)
- [SigmaOS Home](../Home)
