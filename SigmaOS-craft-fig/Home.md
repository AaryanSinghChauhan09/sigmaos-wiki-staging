# SigmaOS-craft-fig

Craft collaborative vector design canvas for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-fig](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-fig)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: drawio, inkscape, libreoffice) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-fig list` | List candidate applications and install status |
| `sigmaos-craft-fig status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-fig launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-fig)
- [Full component guide](../SigmaOS-craft-fig)
- [SigmaOS Home](../Home)
