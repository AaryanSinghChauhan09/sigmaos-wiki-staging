# SigmaOS-craft-craftlibs

Craft shared media and geometry libraries for SigmaOS

## Overview
- **Category**: `craft`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-craft-craftlibs](https://github.com/AaryanSinghChauhan09/SigmaOS-craft-craftlibs)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

| Command | Description |
|---|---|
| `list` | List registered craft components |
| `status` | Show registry status |
| `info <id>` | Show details for one component |

## See Also

- [Registry entry](../Component-SigmaOS-craft-craftlibs.md)
- [SigmaOS Home](../Home)
