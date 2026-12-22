# SigmaOS-shiny

Shiny interactive R/Python web app runtime for SigmaOS

## Overview
Shiny interactive web app runtime

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-shiny <command> [args]
commands:
  info                        runtime/binding detection
  env                         environment exports
  run <script.py> [args...]   run a script with the runtime
  check <module>              check a Python module import
```

## See Also
- [Registry entry](../Component-SigmaOS-shiny)
- [Full component guide](../SigmaOS-shiny)
- [SigmaOS Home](../Home)
