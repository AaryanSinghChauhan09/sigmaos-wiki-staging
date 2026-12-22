# SigmaOS-craft-word

Craft desktop publishing and word studio for SigmaOS

## Overview
Craft desktop publishing and word studio for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

Launcher CLI that detects the best available backing application
(candidates: libreoffice, abiword, gedit) and runs it.

| Command | Description |
|---|---|
| `sigmaos-craft-word list` | List candidate applications and install status |
| `sigmaos-craft-word status` | Detection status (exit 1 if none found) |
| `sigmaos-craft-word launch [app]` | Launch first available app, or a named one; args after `--` pass through |

## See Also
- [Registry entry](../Component-SigmaOS-craft-word)
- [Full component guide](../SigmaOS-craft-word)
- [SigmaOS Home](../Home)
