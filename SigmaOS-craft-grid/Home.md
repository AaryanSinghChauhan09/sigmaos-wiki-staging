# SigmaOS-craft-grid

Craft layout and grid publishing system for SigmaOS

## Overview
Craft layout and grid publishing system for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: libreoffice, gnumeric, ssconvert) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-grid list` | List candidate applications and install status |
| `sigmaos-craft-grid status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-grid launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-grid)
- [Full component guide](../SigmaOS-craft-grid)
- [SigmaOS Home](../Home)
