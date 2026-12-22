# SigmaOS-ms-dos

MS-DOS legacy runtime compatibility layer for SigmaOS

## Overview
MS-DOS legacy runtime compatibility layer for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## See Also

- [Registry entry](../Component-SigmaOS-ms-dos.md)
- [SigmaOS Home](../Home)
