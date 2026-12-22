# SigmaOS-qt

Qt cross-platform GUI toolkit integration for SigmaOS

## Overview
SigmaOS Qt GUI toolkit integration — runtime detection and environment management

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-qt <command> [args]
commands:
  info                        detected Qt toolchain
  env                         Qt environment exports
  launch <app> [args...]      run a Qt application
  qmake [args...]             run qmake6 (or qmake)
  tool <name>                 check whether a Qt tool exists
```

Binary: `sigmaos-qt`

## See Also
- [Registry entry](../Component-SigmaOS-qt)
- [Full component guide](../SigmaOS-qt)
- [SigmaOS Home](../Home)
