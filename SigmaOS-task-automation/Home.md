# SigmaOS-task-automation

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component task-automation — Task automation — systemd .path units: run commands on file/dir change.

## Usage
```bash
sigmaos-automate create mytask ~/Downloads '/usr/local/bin/on-download.sh'
sigmaos-automate list
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

## See Also
- [Registry entry](../Component-SigmaOS-task-automation.md)
- [SigmaOS Home](../Home)
