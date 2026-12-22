# SigmaOS-sciter

Sciter embeddable HTML/CSS/JS UI engine for SigmaOS

## Overview
Sciter embeddable HTML/CSS/JS UI engine

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-sciter <command> [args]
commands:
  info                        runtime/binding detection
  env                         environment exports
  run <script.py> [args...]   run a script with the runtime
  check <module>              check a Python module import
```

## See Also
- [Registry entry](../Component-SigmaOS-sciter)
- [Full component guide](../SigmaOS-sciter)
- [SigmaOS Home](../Home)
