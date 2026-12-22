# SigmaOS-sdl2

SDL2 hardware-accelerated windowing and input layer for SigmaOS

## Overview
SigmaOS SDL2 windowing/input layer integration — runtime detection and environment management

## Architecture & Principles
- `#![forbid(unsafe_code)]` enforced
- Structured error handling via `thiserror`
- Deterministic Arrange-Act-Assert unit tests
- Environment-variable configuration only (no hardcoded credentials)

## Commands

```sh
usage: sigmaos-sdl2 <command> [args]
commands:
  info                        detected SDL2 runtime
  env                         SDL hint environment exports
  launch <app> [args...]      run an SDL2 application
  config [args...]            run sdl2-config
```

Binary: `sigmaos-sdl2`

## See Also
- [Registry entry](../Component-SigmaOS-sdl2)
- [Full component guide](../SigmaOS-sdl2)
- [SigmaOS Home](../Home)
