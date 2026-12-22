# SigmaOS-waydroid

Waydroid Android container integration for SigmaOS

## Overview
Android container session manager: configuration, bind-mount planning, and property management for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## See Also

- [Registry entry](../Component-SigmaOS-waydroid.md)
- [SigmaOS Home](../Home)
