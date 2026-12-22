# SigmaOS-wails

Wails Go desktop webview application framework for SigmaOS

## Overview
Desktop application bridge: JSON-RPC-style message envelopes, call registry, and event dispatch between native backend and webview frontend for SigmaOS

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## See Also

- [Registry entry](../Component-SigmaOS-wails.md)
- [SigmaOS Home](../Home)
