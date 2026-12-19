# SigmaOS-command

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component command — Command runner/dispatcher — run with env/cwd/timeout, which, env, missing-command handler.

## Usage
```bash
sigmaos-command run --env FOO=bar --cwd /tmp make
sigmaos-command which gcc
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

## See Also
- [Registry entry](../Component-SigmaOS-command.md)
- [SigmaOS Home](../Home)
