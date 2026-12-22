# SigmaOS-craft-craftlibs

Craft shared media and geometry libraries for SigmaOS

## Overview
Craft shared media and geometry libraries for SigmaOS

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
