# SigmaOS-craft-cad

Craft CAD drafting and engineering studio for SigmaOS

## Overview
Craft CAD drafting and engineering studio for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: freecad, librecad, solvespace) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-cad list` | List candidate applications and install status |
| `sigmaos-craft-cad status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-cad launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-cad)
- [Full component guide](../SigmaOS-craft-cad)
- [SigmaOS Home](../Home)
