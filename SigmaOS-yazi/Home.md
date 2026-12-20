# SigmaOS-yazi

Launcher for the yazi terminal file manager on SigmaOS.

## Overview

`sigmaos-yazi` detects the `yazi` binary on `PATH` and launches it with
optional passthrough arguments.

- **Category**: tools
- **Language**: Rust (`#![forbid(unsafe_code)]`)
- **License**: GPL-3.0-or-later

## Commands

| Command | Description |
|---|---|
| `sigmaos-yazi list` | List candidate applications and install status |
| `sigmaos-yazi status` | Detection status (exit 1 if not found) |
| `sigmaos-yazi launch` | Launch yazi; args after `--` pass through |

Install the backing application with `sigmaos-pm install yazi`.

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-yazi](https://github.com/AaryanSinghChauhan09/SigmaOS-yazi)

## See Also
- [Registry entry](../Component-SigmaOS-yazi)
- [Full component guide](../SigmaOS-yazi)
- [SigmaOS Home](../Home)
