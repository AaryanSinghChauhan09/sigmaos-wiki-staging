# SigmaOS-craft-voice

Craft voice synthesis and narration studio for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-voice](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-voice)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: audacity, ardour, lmms, hydrogen) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-voice list` | List candidate applications and install status |
| `sigmaos-craft-voice status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-voice launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-voice)
- [Full component guide](../SigmaOS-craft-voice)
- [SigmaOS Home](../Home)
