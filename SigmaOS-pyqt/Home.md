# SigmaOS-pyqt

PyQt desktop application runtime for SigmaOS

## Overview
- **Category**: `platform`
- **Repository**: [AaryanSinghChauhan09/SigmaOS-pyqt](https://github.com/AaryanSinghChauhan09/SigmaOS-pyqt)
- **License**: GPL-3.0-or-later
- **Release Model**: Rolling release (`0.1.0`, no release tags)

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-pyqt <command> [args]
commands:
  info                        runtime/binding detection
  env                         environment exports
  run <script.py> [args...]   run a script with the runtime
  check <module>              check a Python module import
```

## See Also
- [Registry entry](../Component-SigmaOS-pyqt)
- [Full component guide](../SigmaOS-pyqt)
- [SigmaOS Home](../Home)
